#!/usr/bin/env python3
"""Collect one explicit multi-choice answer on loopback; no files or defaults."""
import argparse
import html
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import secrets
import time


def validate_payload(data):
    if not isinstance(data, dict):
        raise ValueError('payload must be an object')
    if not all(isinstance(data.get(k), str) and data[k].strip() for k in ('title', 'question')):
        raise ValueError('title and question are required strings')
    options = data.get('options')
    if not isinstance(options, list) or not options:
        raise ValueError('options must be a nonempty list')
    ids = []
    for option in options:
        if not isinstance(option, dict) or not all(isinstance(option.get(k), str) and option[k].strip() for k in ('id', 'label')):
            raise ValueError('each option needs a nonempty string id and label')
        if type(option.get('exclusive', False)) is not bool:
            raise ValueError('exclusive must be boolean')
        ids.append(option['id'])
    if len(set(ids)) != len(ids):
        raise ValueError('option ids must be unique')
    low, high = data.get('min_choices', 1), data.get('max_choices', len(ids))
    if type(low) is not int or type(high) is not int or not 0 <= low <= high <= len(ids):
        raise ValueError('choice limits must be integers within the option count')
    if type(data.get('allow_text', True)) is not bool:
        raise ValueError('allow_text must be boolean')
    return data


def validate_answer(data, answer):
    if not isinstance(answer, dict):
        raise ValueError('回答格式不正确，请重新提交。')
    ids, text = answer.get('selected_ids'), answer.get('additional_text', '')
    if not isinstance(ids, list) or not all(isinstance(i, str) for i in ids) or len(set(ids)) != len(ids):
        raise ValueError('选择项格式不正确或重复，请重新选择。')
    options = {o['id']: o for o in data['options']}
    if any(i not in options for i in ids):
        raise ValueError('选项已失效，请重新打开当前题目。')
    if not isinstance(text, str) or len(text) > 10000:
        raise ValueError('补充说明最多可填写10000字。')
    text = text.strip()
    if not data.get('allow_text', True) and text:
        raise ValueError('本题不接受补充说明，请选择适用项。')
    if any(options[i].get('exclusive') for i in ids) and len(ids) != 1:
        raise ValueError('互斥项不能与其他选项同时选择。')
    low, high = data.get('min_choices', 1), data.get('max_choices', len(options))
    if len(ids) > high or (len(ids) < low and not (not ids and text and data.get('allow_text', True))):
        raise ValueError('请选择{}至{}项{}。'.format(low, high, '，或补充说明' if data.get('allow_text', True) else ''))
    return {'selected_ids': ids, 'selected_labels': [options[i]['label'] for i in ids], 'additional_text': text}


def render_page(data):
    escape = html.escape
    cards = ''.join('<label class="choice"><input type="checkbox" name="choice" value="{}" data-exclusive="{}"><span>{}</span></label>'.format(
        escape(o['id'], quote=True), 'true' if o.get('exclusive') else 'false', escape(o['label'])) for o in data['options'])
    text = '<label for="extra">补充说明（可选）</label><textarea id="extra" rows="4" maxlength="10000"></textarea>' if data.get('allow_text', True) else ''
    return '''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>''' + escape(data['title']) + '''</title><style>
body{font:16px/1.6 system-ui,sans-serif;background:#f5f6f8;color:#18202c;margin:0;padding:24px}
main{max-width:640px;margin:24px auto;background:white;padding:28px;border-radius:12px}h1{font-size:24px;margin:0 0 12px}
fieldset{border:0;padding:0;margin:20px 0}legend{font-weight:600;margin-bottom:12px}.choice{display:flex;gap:12px;align-items:center;padding:12px;border:1px solid #c5cbd4;border-radius:8px;margin:8px 0;cursor:pointer}
input{width:20px;height:20px;flex:none}textarea{box-sizing:border-box;width:100%;font:inherit;padding:10px;border:1px solid #737f90;border-radius:6px}
button{font:inherit;background:#164ac2;color:white;border:0;border-radius:8px;padding:10px 24px;margin-top:16px;cursor:pointer}button:disabled{opacity:.65;cursor:default}
:focus-visible{outline:3px solid #ec9700;outline-offset:3px}#status{min-height:24px}.hint{color:#4d596b;font-size:14px}
</style><main><h1>''' + escape(data['title']) + '''</h1><p id="question">''' + escape(data['question']) + '''</p>
<p class="hint">可勾选多项，也可取消勾选；点击“提交回答”后才发送。没有预选项。</p>
<form><fieldset><legend>请选择适用项</legend>''' + cards + '''</fieldset>''' + text + '''
<p id="status" role="status" aria-live="polite"></p><button type="submit">提交回答</button></form></main>
<script>
const form=document.querySelector('form'),boxes=[...document.querySelectorAll('[name=choice]')],status=document.querySelector('#status');
boxes.forEach(box=>box.addEventListener('change',()=>{if(!box.checked)return;boxes.forEach(other=>{if(other!==box&&(box.dataset.exclusive==='true'||other.dataset.exclusive==='true'))other.checked=false})}));
form.addEventListener('submit',async event=>{event.preventDefault();const button=form.querySelector('button');button.disabled=true;
try{const response=await fetch(location.pathname,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({selected_ids:boxes.filter(b=>b.checked).map(b=>b.value),additional_text:document.querySelector('#extra')?.value||''})});
const body=await response.json();if(!response.ok)throw new Error(body.error);status.textContent='回答已提交，可以关闭此页。';form.querySelectorAll('input,textarea').forEach(el=>el.disabled=true)}
catch(error){status.textContent='未提交：'+error.message;button.disabled=false}});
</script></html>'''


def collect(data, timeout):
    answer = None
    route = '/' + secrets.token_urlsafe(24)
    page = render_page(data).encode('utf-8')

    class Handler(BaseHTTPRequestHandler):
        def setup(self):
            super().setup()
            self.connection.settimeout(5)

        def log_message(self, *_):
            pass

        def send(self, status, content, kind='application/json; charset=utf-8'):
            self.send_response(status)
            self.send_header('Content-Type', kind)
            self.send_header('Content-Length', str(len(content)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Content-Security-Policy', "default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; connect-src 'self'; form-action 'self'; frame-ancestors 'none'")
            self.end_headers()
            self.wfile.write(content)

        def do_GET(self):
            self.send(200, page, 'text/html; charset=utf-8') if self.path == route else self.send(404, b'{}')

        def do_POST(self):
            nonlocal answer
            if self.path != route:
                self.send(404, b'{}')
                return
            try:
                if self.headers.get_content_type() != 'application/json':
                    raise ValueError('请通过当前表单提交回答。')
                length = int(self.headers.get('Content-Length', '0'))
                if not 0 < length <= 65536:
                    raise ValueError('invalid request length')
                candidate = validate_answer(data, json.loads(self.rfile.read(length)))
            except (ValueError, OSError) as error:
                self.send(400, json.dumps({'error': str(error)}, ensure_ascii=False).encode('utf-8'))
                return
            self.send(200, b'{"submitted":true}')
            answer = candidate

    with HTTPServer(('127.0.0.1', 0), Handler) as server:
        server.timeout = 0.5
        print('QUESTION_URL: http://127.0.0.1:{}{}'.format(server.server_port, route), flush=True)
        deadline = time.monotonic() + timeout
        while answer is None and time.monotonic() < deadline:
            server.handle_request()
    return answer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--payload', type=Path, required=True)
    parser.add_argument('--timeout', type=float, default=900)
    args = parser.parse_args()
    if not 0 < args.timeout <= 86400:
        parser.error('timeout must be positive and at most 86400 seconds')
    try:
        data = validate_payload(json.loads(args.payload.read_text(encoding='utf-8')))
        answer = collect(data, args.timeout)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    except KeyboardInterrupt:
        print('UNANSWERED: interrupted', flush=True)
        return 2
    if answer is None:
        print('UNANSWERED: timed out; no choice was adopted', flush=True)
        return 2
    print('ANSWER: ' + json.dumps(answer, ensure_ascii=False), flush=True)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

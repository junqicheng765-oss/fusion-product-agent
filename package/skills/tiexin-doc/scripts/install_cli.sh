#!/usr/bin/env bash
set -euo pipefail

default_cli_url="https://oss.17usoft.com/toca-visual-express/product/im/5935b6d1711f457ea044677e91f67089_1628601968."
default_sha256="b0b99ba12b12d0375da3263ee214ec47f73ccd3500fe16f3d06e779bad07b8a9"

cli_url="${TIEXIN_CLI_DOWNLOAD_URL:-${default_cli_url}}"
expected_sha256="${TIEXIN_CLI_SHA256:-}"
if [[ -z "${expected_sha256}" && "${cli_url}" == "${default_cli_url}" ]]; then
  expected_sha256="${default_sha256}"
fi
install_dir="${TIEXIN_CLI_INSTALL_DIR:-/usr/local/bin}"
install_path="${install_dir}/tiexin-cli"
force_reinstall="${TIEXIN_CLI_FORCE_REINSTALL:-0}"

existing_cli=""
if [[ -x "${install_path}" ]]; then
  existing_cli="${install_path}"
elif command -v tiexin-cli >/dev/null 2>&1; then
  existing_cli="$(command -v tiexin-cli)"
fi

if [[ -n "${existing_cli}" && "${force_reinstall}" != "1" ]]; then
  echo "Existing tiexin-cli found; reusing without reinstall"
  echo "installed=${existing_cli}"
  if ! "${existing_cli}" upgrade --check --format json; then
    echo "existing CLI was preserved; set TIEXIN_CLI_FORCE_REINSTALL=1 only for explicit repair" >&2
    exit 1
  fi
  exit 0
fi

case "${cli_url}" in
  https://*) ;;
  *)
    echo "TIEXIN_CLI_DOWNLOAD_URL must use https://; got ${cli_url}" >&2
    exit 1
    ;;
esac

if [[ -z "${expected_sha256}" ]]; then
  echo "TIEXIN_CLI_SHA256 is required when overriding TIEXIN_CLI_DOWNLOAD_URL" >&2
  exit 1
fi

mkdir -p "${install_dir}"

tmp_file="$(mktemp)"
cleanup() {
  rm -f "${tmp_file}"
}
trap cleanup EXIT

if command -v curl >/dev/null 2>&1; then
  curl -fsSL --proto '=https' --tlsv1.2 "${cli_url}" -o "${tmp_file}"
elif command -v wget >/dev/null 2>&1; then
  wget --https-only --secure-protocol=TLSv1_2 -qO "${tmp_file}" "${cli_url}"
else
  echo "curl or wget is required to download tiexin-cli" >&2
  exit 1
fi

sha_cmd=""
if command -v sha256sum >/dev/null 2>&1; then
  sha_cmd="sha256sum"
elif command -v shasum >/dev/null 2>&1; then
  sha_cmd="shasum -a 256"
elif command -v openssl >/dev/null 2>&1; then
  sha_cmd="openssl_dgst"
fi

if [[ -z "${sha_cmd}" ]]; then
  echo "no sha256 tool available (need one of: sha256sum, shasum, openssl); refusing to install unverified binary" >&2
  exit 1
fi

if [[ "${sha_cmd}" == "openssl_dgst" ]]; then
  actual_sha256="$(openssl dgst -sha256 "${tmp_file}" | awk '{print $NF}')"
else
  actual_sha256="$(${sha_cmd} "${tmp_file}" | awk '{print $1}')"
fi

if [[ "${actual_sha256}" != "${expected_sha256}" ]]; then
  echo "sha256 mismatch for tiexin-cli" >&2
  echo "expected: ${expected_sha256}" >&2
  echo "actual:   ${actual_sha256}" >&2
  exit 1
fi

if command -v install >/dev/null 2>&1; then
  install -m 0755 "${tmp_file}" "${install_path}"
else
  cp "${tmp_file}" "${install_path}"
  chmod 0755 "${install_path}"
fi

cat <<EOF
installed=${install_path}

If plain tiexin-cli is not visible in the current Agent process, use:
  ${install_path}

Restart existing terminal/IDE/Agent sessions before expecting PATH changes to be visible.

Verify:
  ${install_path} --version
EOF

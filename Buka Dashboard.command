#!/bin/bash
# Double-click file ini di Finder untuk menjalankan server lokal dan membuka
# dashboard Modul 4 di browser. Biarkan jendela Terminal tetap terbuka selama
# dashboard dipakai. Tekan Ctrl+C di Terminal untuk mematikan server.

cd "$(dirname "$0")" || exit 1

PORT="${PORT:-8000}"
URL="http://localhost:${PORT}/dashboard.html"
NO_OPEN="${NO_OPEN:-0}"

if lsof -nP -iTCP:"$PORT" -sTCP:LISTEN >/dev/null 2>&1; then
  echo "Server sudah jalan di port ${PORT}."
  [ "$NO_OPEN" = "1" ] || open "$URL"
  echo "Dashboard: ${URL}"
  echo
  echo "Tekan Enter untuk menutup jendela ini."
  echo "Server yang sudah ada tetap jalan; dashboard masih bisa dibuka."
  read -r
  exit 0
fi

echo "Menjalankan server di port ${PORT} ..."
echo "Dashboard: ${URL}"
echo
echo "Biarkan jendela Terminal ini tetap terbuka selama memakai dashboard."
echo "Tekan Ctrl+C untuk mematikan server."
echo

# Buka browser setelah server siap.
if [ "$NO_OPEN" != "1" ]; then
  ( sleep 1; open "$URL" ) &
fi

exec python3 -m http.server "$PORT"

#!/bin/bash
u="$1"
r=$(curl -s -o /dev/null -L --max-time 25 -r 0-2047 -A "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36" -w "%{http_code} %{url_effective}" "$u" 2>/dev/null)
printf '%s\t%s\n' "$u" "${r:-000}"

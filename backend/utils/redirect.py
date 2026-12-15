import html
import json
from urllib.parse import urljoin


def redirect(base_url: str | None, url: str) -> str:
    """
    redirect to a url
    """

    base = f"{base_url.rstrip('/')}/" if base_url else "/"
    target_url = urljoin(base, url.lstrip("/")) if not url.startswith(("http://", "https://")) else url


    safe_js_url = json.dumps(target_url).replace("<", "\\u003c")
    safe_html_url = html.escape(target_url, quote=True)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta http-equiv="refresh" content="0; url={safe_html_url}">
    <title>Redirecting...</title>
</head>
<body>
    <script>
        window.location.replace({safe_js_url});
    </script>
    <noscript>
        <p>Redirecting to <a href="{safe_html_url}">{safe_html_url}</a>...</p>
    </noscript>
</body>
</html>"""
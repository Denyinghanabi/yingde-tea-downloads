export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname !== '/' && url.pathname !== '/index.html') {
      return env.ASSETS.fetch(request);
    }
    if (!['GET', 'HEAD'].includes(request.method)) {
      return new Response('Method not allowed', {
        status: 405,
        headers: { Allow: 'GET, HEAD' },
      });
    }
    url.pathname = '/downloads/1.zip';
    url.search = '';
    const archive = await env.ASSETS.fetch(new Request(url, request));
    const headers = new Headers(archive.headers);
    if (archive.ok || archive.status === 304) {
      headers.set('Content-Type', 'application/zip');
      headers.set('Content-Disposition', 'attachment; filename="1.zip"');
    }
    headers.set('Cache-Control', 'no-store');
    headers.set('X-Content-Type-Options', 'nosniff');
    return new Response(archive.body, {
      status: archive.status,
      statusText: archive.statusText,
      headers,
    });
  },
};

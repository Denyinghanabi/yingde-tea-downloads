import { RELEASE, FILES } from './download-files.js';

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const file = FILES[url.pathname];
    if (!file) {
      return env.ASSETS.fetch(request);
    }
    if (!['GET', 'HEAD'].includes(request.method)) {
      return new Response('Method not allowed', {
        status: 405,
        headers: { Allow: 'GET, HEAD' },
      });
    }
    const upstreamHeaders = new Headers();
    for (const name of ['Range', 'If-Range', 'If-None-Match', 'If-Modified-Since']) {
      if (request.headers.has(name)) upstreamHeaders.set(name, request.headers.get(name));
    }
    let archive;
    try {
      archive = await fetch(RELEASE + file.asset, {
        method: request.method,
        headers: upstreamHeaders,
        redirect: 'follow',
      });
    } catch {
      return unavailable();
    }
    if (!archive.ok && ![304, 416].includes(archive.status)) {
      return unavailable();
    }
    const headers = new Headers();
    for (const name of ['Content-Length', 'Content-Range', 'Accept-Ranges', 'ETag', 'Last-Modified']) {
      if (archive.headers.has(name)) headers.set(name, archive.headers.get(name));
    }
    headers.set('Content-Type', 'application/zip');
    headers.set('Content-Disposition', `attachment; filename="${file.asset}"`);
    headers.set('Cache-Control', 'no-store');
    headers.set('X-Content-Type-Options', 'nosniff');
    return new Response(archive.body, {
      status: archive.status,
      statusText: archive.statusText,
      headers,
    });
  },
};

function unavailable() {
  return new Response('Download temporarily unavailable. Please try again.', {
    status: 502,
    headers: { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store' },
  });
}

// Cloudflare Worker for the review copy (staging).
// Static files are served by Workers static assets. Only the MP4 files run through this code
// (see run_worker_first in wrangler.jsonc): Workers static assets answer Range requests with
// 200 and the whole file, but Safari on iPhone/Mac needs 206 Partial Content to play video.
// Access protection (Cloudflare Access) sits in front of the Worker and is set in the dashboard.

const ROBOTS = 'noindex, nofollow, noarchive';

export function parseRange(header, size) {
  const m = /^bytes=(\d*)-(\d*)$/.exec((header || '').trim());
  if (!m || (m[1] === '' && m[2] === '')) return null; // missing, multi-range or malformed: send whole file
  let start, end;
  if (m[1] === '') {
    const suffix = Number(m[2]);
    if (suffix === 0) return 'unsatisfiable';
    start = Math.max(0, size - suffix);
    end = size - 1;
  } else {
    start = Number(m[1]);
    end = m[2] === '' ? size - 1 : Math.min(Number(m[2]), size - 1);
  }
  if (start >= size || start > end) return 'unsatisfiable';
  return { start, end };
}

export default {
  async fetch(request, env) {
    const range = request.headers.get('Range');
    // Ask for the whole file without Range or conditional headers, then cut it here.
    const asset = await env.ASSETS.fetch(new Request(request.url, { method: 'GET' }));
    const headers = new Headers(asset.headers);
    headers.set('X-Robots-Tag', ROBOTS);
    headers.set('Accept-Ranges', 'bytes');
    if (asset.status !== 200) {
      return new Response(request.method === 'HEAD' ? null : asset.body, { status: asset.status, headers });
    }
    const body = await asset.arrayBuffer();
    const size = body.byteLength;
    const r = parseRange(range, size);
    if (r === 'unsatisfiable') {
      headers.delete('Content-Length');
      headers.set('Content-Range', `bytes */${size}`);
      return new Response(null, { status: 416, headers });
    }
    if (!r) {
      headers.set('Content-Length', String(size));
      return new Response(request.method === 'HEAD' ? null : body, { status: 200, headers });
    }
    headers.set('Content-Range', `bytes ${r.start}-${r.end}/${size}`);
    headers.set('Content-Length', String(r.end - r.start + 1));
    return new Response(request.method === 'HEAD' ? null : body.slice(r.start, r.end + 1), { status: 206, headers });
  },
};

import http from 'k6/http';
import { check, sleep } from 'k6';
export let options = {
  vus: 20,
  duration: '3m',
  thresholds: {
    'http_req_duration{type:GET_boards}': ['p(95)<800'],
    'errors': ['rate<0.01']
  }
};
export default function () {
  const BASE = __ENV.BASE_URL || 'http://localhost:3000';
  let login = http.post(`${BASE}/api/v1/auth/login`, JSON.stringify({email:'perfUser@example.com', password:'Password123!'}), { headers: { 'Content-Type':'application/json' }});
  let tok = login.json('token');
  let headers = { Authorization: `Bearer ${tok}`, 'Content-Type': 'application/json' };
  let b = http.post(`${BASE}/api/v1/boards`, JSON.stringify({ name: `perf-${__ITER}` }), { headers });
  check(b, { 'create board 201': (r) => r.status === 201 });
  let boardId = b.json('id');
  http.post(`${BASE}/api/v1/cards`, JSON.stringify({ boardId, title: 'card1', column: 'todo' }), { headers });
  http.post(`${BASE}/api/v1/cards`, JSON.stringify({ boardId, title: 'card2', column: 'todo' }), { headers });
  sleep(1);
}

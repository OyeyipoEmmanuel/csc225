const ws = new WebSocket('https://api.omnixsystem.io/service/ws');
ws.onopen = () => console.log('WebSocket open');
ws.onerror = (e) => console.error('WebSocket error', e);
ws.onclose = () => console.log('WebSocket closed');
ws.onmessage = (msg) => console.log('Message received', msg.data);
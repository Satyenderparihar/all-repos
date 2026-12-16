chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message.type !== 'mcp_tool_call') return;

  (async () => {
    if (message.tool !== 'studio_ping') {
      throw new Error(`Unknown tool: ${message.tool}`);
    }

    const args = message.args || {};
    if (args.note !== undefined && typeof args.note !== 'string') {
      throw new Error('note must be a string');
    }

    const stored = await chrome.storage.local.get(['count', 'lastNote']);
    const nextCount = (stored.count || 0) + 1;
    const nextNote = args.note !== undefined ? args.note : (stored.lastNote || '');

    await chrome.storage.local.set({
      count: nextCount,
      lastNote: nextNote,
      updatedAt: new Date().toISOString()
    });

    return {
      ok: true,
      plugin: 'satyanarayan-starter',
      count: nextCount,
      lastNote: nextNote
    };
  })().then(sendResponse, (error) => {
    sendResponse({
      isError: true,
      content: [{ type: 'text', text: error?.message || String(error) }]
    });
  });

  return true;
});

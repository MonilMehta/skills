// Pass an existing Playwright Chromium Page and a CSS selector for text elements.
// No navigation, page text collection, package imports or file writes.
module.exports = async function renderedFonts(page, selector) {
  if (!selector?.trim()) throw new Error("Select the text elements to inspect.");
  await page.evaluate(() => document.fonts.ready.then(() => true));
  const session = await page.context().newCDPSession(page);
  try {
    await session.send("DOM.enable");
    await session.send("CSS.enable");
    const { root } = await session.send("DOM.getDocument");
    const { nodeIds } = await session.send("DOM.querySelectorAll", {
      nodeId: root.nodeId, selector,
    });
    if (!nodeIds.length) throw new Error(`No matches for ${selector}`);

    const properties = new Set([
      "font-family", "font-size", "font-weight", "font-style", "line-height",
      "letter-spacing", "font-variant-numeric", "font-variation-settings",
      "font-optical-sizing", "font-feature-settings", "text-transform",
    ]);
    return await Promise.all(nodeIds.map(async (nodeId, index) => {
      const [{ computedStyle }, { fonts }] = await Promise.all([
        session.send("CSS.getComputedStyleForNode", { nodeId }),
        session.send("CSS.getPlatformFontsForNode", { nodeId }),
      ]);
      const css = Object.fromEntries(computedStyle
        .filter(({ name }) => properties.has(name))
        .map(({ name, value }) => [name, value]));
      return { selector, index, css, rendered: fonts };
    }));
  } finally {
    await session.detach();
  }
};

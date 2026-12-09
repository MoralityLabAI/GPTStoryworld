import { PRERENDERED_RENDERERS } from "./prerendered_stages.mjs";
import { PIXEL_RENDERERS } from "./pixel_stages.mjs";
import { ATMOSPHERIC_RENDERERS } from "./canvas_atmospheric.mjs";
import { ANALYTICAL_RENDERERS } from "./canvas_analytical.mjs";

export const ALL_STYLE_RENDERERS = {
  ...PRERENDERED_RENDERERS,
  ...PIXEL_RENDERERS,
  ...ATMOSPHERIC_RENDERERS,
  ...ANALYTICAL_RENDERERS,
};

export function renderStyleFrame(styleId, ctx, width, height, timeSec, telemetry, meta) {
  const fn = ALL_STYLE_RENDERERS[styleId];
  if (typeof fn === "function") {
    fn(ctx, width, height, timeSec, telemetry, meta);
    return true;
  }
  ctx.fillStyle = meta?.palette?.bg || "#111";
  ctx.fillRect(0, 0, width, height);
  return false;
}

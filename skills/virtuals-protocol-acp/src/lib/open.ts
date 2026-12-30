// =============================================================================
// Open a URL in the user's default browser. Platform-specific, no dependencies.
// =============================================================================

import { execFile } from "child_process";

export function openUrl(url: string): void {
  // Only web addresses, and never through a shell.
  if (!/^https?:\/\//i.test(url)) return;
  const platform = process.platform;
  const [cmd, args]: [string, string[]] =
    platform === "darwin"
      ? ["open", [url]]
      : platform === "win32"
        ? ["rundll32", ["url.dll,FileProtocolHandler", url]]
        : ["xdg-open", [url]];

  execFile(cmd, args, (err) => {
    if (err) {
      // Silently fail — the URL is always printed as fallback
    }
  });
}

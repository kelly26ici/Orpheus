import DemoPageClient from "./demo-page-client";

// The chat providers read query parameters through nuqs. Rendering this route
// dynamically avoids shipping only the static Suspense fallback as the page.
export const dynamic = "force-dynamic";

export default function Page() {
  return <DemoPageClient />;
}

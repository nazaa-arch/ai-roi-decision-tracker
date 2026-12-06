import type { Metadata } from "next";
import type { ReactNode } from "react";

export const metadata: Metadata = {
  title: "AI ROI & Decision-Workflow Readiness Tracker",
  description: "Map team decision workflows, HITL checkpoints, and pre/post-AI ROI metrics.",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body style={{ margin: 0, fontFamily: "system-ui, sans-serif", background: "#0b0f19", color: "#e2e8f0" }}>
        {children}
      </body>
    </html>
  );
}

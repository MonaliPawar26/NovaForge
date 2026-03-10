import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "NovaForge AI – Agentic Startup Intelligence",
  description: "Multi-agent AI platform for startup strategy, market research, and investor pitch generation",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" className="dark">
      <body className="min-h-screen bg-dark-900 text-slate-100 antialiased">
        {children}
      </body>
    </html>
  );
}

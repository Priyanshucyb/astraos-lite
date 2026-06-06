import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "AstraOS Lite",
  description: "Human -> Intent -> Task"
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}

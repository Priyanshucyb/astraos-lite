import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./app/**/*.{js,ts,jsx,tsx}", "./components/**/*.{js,ts,jsx,tsx}"],
  theme: {
    extend: {
      colors: {
        ink: "#111827",
        panel: "#f7f7f2",
        signal: "#14b8a6",
        ember: "#f97316"
      }
    }
  },
  plugins: []
};

export default config;

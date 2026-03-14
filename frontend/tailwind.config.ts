import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        campus: {
          navy: "#0f172a",
          gold: "#eab308",
          sage: "#84cc16",
          slate: "#334155",
        },
      },
    },
  },
  plugins: [],
};
export default config;

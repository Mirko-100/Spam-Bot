import { pixelBasedPreset, type TailwindConfig } from "@react-email/components";

// Paleta po uzoru na Shop MrBeast (basement.studio): crno, roza, žuta, plava, ljubičasta
export const theme: TailwindConfig = {
  presets: [pixelBasedPreset],
  theme: {
    extend: {
      colors: {
        ink: "#000000",
        paper: "#ffffff",
        pink: "#ff9398",
        yellow: "#ffe23a",
        gold: "#ecd06f",
        blue: "#5b8def",
        purple: "#c79bf5",
      },
      fontFamily: {
        display: ["Anton", "Impact", "Haettenschweiler", "Arial Narrow Bold", "sans-serif"],
        sans: ["Inter", "Helvetica", "Arial", "sans-serif"],
      },
      screens: {
        mobile: { max: "600px" },
      },
    },
  },
};

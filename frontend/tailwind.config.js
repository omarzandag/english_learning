/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        navy: {
          50: "#eef3f8",
          100: "#d9e4f0",
          700: "#1a3d66",
          800: "#102a47",
          900: "#0b1f36",
        },
        leaf: {
          50: "#e8f6ef",
          100: "#d3efe0",
          600: "#1f8a4c",
          700: "#187341",
        },
      },
      boxShadow: {
        card: "0 16px 40px -24px rgba(16, 42, 71, 0.45)",
      },
    },
  },
  plugins: [],
};

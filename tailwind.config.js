/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      fontFamily: {
        sans: ['Roboto', 'Inter', 'sans-serif'],
      },
      colors: {
        primary: '#CCFF00',
        'background-dark': '#0A0D13',
        surface: '#141820',
        'surface-elevated': '#1E2330',
        'text-primary': '#F0F2F8',
        'text-secondary': '#7A8399',
        success: '#00E676',
        error: '#FF3D00',
        accent: '#2979FF',
      },
      padding: {
        'safe-top': 'env(safe-area-inset-top, 24px)',
        'safe-bottom': 'env(safe-area-inset-bottom, 24px)',
      }
    },
  },
  plugins: [],
}

import typography from '@tailwindcss/typography'

const v = (name) => `rgb(var(--c-${name}) / <alpha-value>)`

/** @type {import('tailwindcss').Config} */
export default {
    content: ['./index.html', './src/**/*.{vue,js}'],
    theme: {
        extend: {
            fontFamily: {
                sans: ['Roboto', 'system-ui', 'sans-serif'],
                display: ['Montserrat', 'system-ui', 'sans-serif'],
            },
            // Couleurs définies par thème dans src/themes.css
            colors: {
                surface: {
                    DEFAULT: v('surface'),
                    secondary: v('surface-2'),
                    tertiary: v('surface-3'),
                    border: v('border'),
                },
                accent: {
                    DEFAULT: v('accent'),
                    hover: v('accent-hover'),
                    light: v('accent-light'),
                },
                heading: v('heading'),
                navy: {
                    DEFAULT: v('heading'),
                    light: v('heading'),
                },
                cta: {
                    DEFAULT: v('cta'),
                    hover: v('cta-hover'),
                },
                'on-accent': v('on-accent'),
                text: {
                    primary: v('text'),
                    secondary: v('text-2'),
                    muted: v('muted'),
                },
            },
        },
    },
    plugins: [typography],
}

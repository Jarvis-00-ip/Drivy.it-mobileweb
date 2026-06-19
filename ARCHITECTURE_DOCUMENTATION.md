# DRIVY.IT - Documentazione Architetturale per Agenti AI

Questo documento è stato creato per fornire a una futura istanza AI (o a uno sviluppatore) tutte le informazioni necessarie per comprendere, manutenere ed espandere l'applicazione Web (PWA) DRIVY.IT. L'obiettivo dell'app è fornire un clone 1:1 dell'applicazione Android nativa (sviluppata in Jetpack Compose).

## 1. Stack Tecnologico
- **Framework Core**: Vue 3 (Composition API, `<script setup>`)
- **Routing**: Vue Router (`vue-router`)
- **State Management**: Pinia (`pinia`)
- **Styling**: TailwindCSS (con configurazione di colori personalizzati "Neon" e "Premium Dark")
- **Icone**: `unplugin-icons` (Icone Material Design `~icons/mdi/...`)
- **Backend/Database**: Firebase (Authentication + Firestore)
- **Build Tool**: Vite con plugin PWA (`vite-plugin-pwa`)

## 2. Struttura del Progetto
La root del progetto frontend si trova in `/src`:
- `components/`: Componenti riutilizzabili (es. `BottomNav.vue`).
- `layouts/`: Layout di pagina (es. `AppLayout.vue` che include la TopBar e la BottomNav).
- `views/`: Pagine principali e sotto-schermate.
  - Sotto-cartella `auth/`: `Signin.vue`, `Signup.vue`.
  - Sotto-cartella `community/`: `CreatePost.vue`, `PostDetail.vue`.
- `stores/`: Store globali di Pinia (`useUserStore.js`, `useQuizStore.js`).
- `services/`: Interfacce per comunicare con Firebase (`communityService.js`).
- `router/index.js`: Configurazione delle rotte e Navigation Guards.

## 3. Struttura dei Dati (Firestore)

Il progetto si basa fortemente su Google Cloud Firestore. Di seguito le collezioni principali e i contratti dati:

### `users/{uid}` (Documento Utente)
- `email`: string
- `username`: string (facoltativo, default è la parte prima della @)
- `school_id`: string (Riferimento all'autoscuola, es. "autoscuola_roma_1")
- `vehicle`: object (Marca, Modello, Anno, ecc.)
- `personal_info`: object (Età, Genere, Città)

### `users/{uid}/quiz_results/{quizId}` (Sottocollezione Risultati)
Ogni volta che un utente termina un quiz, viene salvato un log:
- `timestamp`: server timestamp
- `score`: number (risposte corrette)
- `total`: number (es. 40)
- `passed`: boolean
- `mode`: string ("simulation" o "errors")
- `answers`: array di oggetti (le risposte date con la correzione)

### `community_posts` (Collezione Globale)
- `author_id`: string (Riferimento all'UID dell'utente)
- `author_name`: string
- `author_rank`: string (es. "Novellino", "Maestro del Codice")
- `vehicle`: string (es. "Fiat Panda")
- `category`: string (es. "Motori & Auto", "Aiuto Patente")
- `title`: string
- `text`: string
- `upvotes`: number
- `created_at`: server timestamp

### `community_posts/{postId}/comments/{commentId}` (Sottocollezione Commenti)
- `author_id`: string
- `author_name`: string
- `text`: string
- `created_at`: server timestamp

### `invitation_codes` (Collezione Globale)
Usata per associare un allievo a un'autoscuola.
- `{codeId}`: Il documento ha per ID il codice stesso (es. "AB12CD")
- `school_id`: string (es. "autoscuola_roma_1")
- `used_by`: array di stringhe (UID degli utenti che l'hanno usato) oppure boolean se monouso.

## 4. Logiche di Gamification (Pinia)
Lo store `useUserStore.js` implementa logiche algoritmiche (attualmente mockate nel frontend in assenza di dati massivi reali) per calcolare:
- **Rank Utente**: Passa da "Novellino" a "Maestro del Codice" in base al `totalQuizzes`.
- **Titolo Ironico**: Calcolato trovando l'argomento in cui l'utente commette più errori (es. se sbaglia "Precedenza", diventa "L'acerrimo nemico degli STOP").

## 5. Navigazione e Flusso Pagine
- `/` -> `Home.vue`: Mostra News, post caldi e griglia argomenti quiz.
- `/exam` -> `Exam.vue`: Pulsantone di Simulazione Esame.
- `/theory` -> `Theory.vue`: Lista argomenti del manuale.
- `/community` -> `CommunityFeed.vue`: Feed social in stile Reddit con filtri orizzontali.
- `/profile` -> `Profile.vue`: Layout ad "Accordion" con anagrafica, statistiche (grafico torta), autoscuola (inserimento codice) e garage (inserimento auto).

Tutte queste pagine sono figlie di `AppLayout.vue` e mostrano la `BottomNav`.

Le **sotto-schermate** (che occupano lo schermo intero nascondendo la BottomNav) sono:
- `/quiz-session`: Il quiz vero e proprio.
- `/quiz-result`: Riepilogo a fine quiz.
- `/error-review`: Lista errori passati per ripasso.
- `/post/:id` e `/create-post`: Dettagli post e form creazione.
- `/theory/:id`: Lettore del capitolo.
- `/calendar`: Visualizzazione eventi/lezioni dell'autoscuola.

## 6. Autenticazione
Gestita tramite `firebase/auth`. Nel `router/index.js` è presente una *Navigation Guard* che blocca l'accesso alle pagine private se l'utente non è autenticato (reindirizzando a `/login`) e viceversa.

## 7. Linee Guida di Stile e UI (Cruciale)
Il design **DEVE** rispecchiare l'app Jetpack Compose nativa.
- Usa classi Tailwind per arrotondare drasticamente gli angoli (`rounded-2xl`, `rounded-3xl` o `rounded-[20px]`).
- I colori principali configurati in `tailwind.config.js` sono:
  - `primary`: `#CCFF00` (Verde Neon/Lime, usato per call-to-action primarie e icone).
  - `background-dark`: `#121212` (Sfondo globale dell'app).
  - `surface` e `surface-elevated`: Tonalità di grigio scuro per le Card.
  - `error`: `#FF4D4D` e `success`: `#00E676`.
- Ricorda di gestire le **Safe Area** su iOS usando `pt-safe-top` e `pb-safe-bottom` (impostati in index.css con le variabili `env(safe-area-inset-top)`).

## Istruzioni per la Nuova Istanza AI:
Se stai leggendo questo file per riprendere lo sviluppo:
1. Inizia leggendo `AppLayout.vue`, `router/index.js` e i file in `stores/`.
2. Assicurati che ogni nuovo componente aderisca strettamente all'uso dei colori definiti e non usi colori di default di Tailwind (es. non usare `bg-red-500`, ma usa `bg-error`).
3. Rispetta la fedeltà visiva 1:1 con il design Android; l'utente tiene molto al fatto che questa app Web sembri nativa.

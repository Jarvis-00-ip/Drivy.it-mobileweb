import { initializeApp } from "firebase/app";
import { getAuth } from "firebase/auth";
import { getFirestore } from "firebase/firestore";

// TODO: Replace with actual Firebase config
const firebaseConfig = {
  apiKey: "AIzaSyCYwczJCuIQMla0Yfoq2lcoIb8JXkfTvmc",
  authDomain: "scuolaguida-9a263.firebaseapp.com",
  projectId: "scuolaguida-9a263",
  storageBucket: "scuolaguida-9a263.firebasestorage.app",
  messagingSenderId: "492319405162",
  appId: "1:492319405162:web:bc671f246b560889cd4613",
  measurementId: "G-33T8YYMYQD"
};

const app = initializeApp(firebaseConfig);
const auth = getAuth(app);
const db = getFirestore(app);

export { auth, db };

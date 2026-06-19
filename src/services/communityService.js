import { db, auth } from '../firebase'
import { collection, query, orderBy, limit, getDocs, doc, runTransaction, where } from 'firebase/firestore'

export const fetchPosts = async (category = null) => {
  try {
    let q = query(collection(db, 'community_posts'), orderBy('createdAt', 'desc'), limit(50))
    if (category) {
      q = query(collection(db, 'community_posts'), where('category', '==', category), orderBy('createdAt', 'desc'), limit(50))
    }
    const snapshot = await getDocs(q)
    return snapshot.docs.map(doc => ({ id: doc.id, ...doc.data() }))
  } catch (e) {
    console.error("Errore fetch posts:", e)
    // Return mock data for preview if DB is empty or fails
    return [
      {
        id: '1',
        author_name: 'Giulia',
        author_rank: 'Allieva Volenterosa',
        vehicle: 'Fiat 500',
        text: 'Qualcuno può spiegarmi la differenza tra sosta e fermata?',
        category: 'Aiuto Patente',
        upvotes: 12,
        upvoted_by: []
      },
      {
        id: '2',
        author_name: 'Marco',
        author_rank: 'Maestro del Codice',
        vehicle: 'Alfa Romeo Giulietta',
        text: 'Oggi ho finalmente preso la patente! Grazie a tutti per i consigli 🚗💨',
        category: 'Motori & Auto',
        upvotes: 45,
        upvoted_by: []
      }
    ]
  }
}

export const toggleUpvote = async (postId) => {
  const user = auth.currentUser
  if (!user) return false

  const postRef = doc(db, 'community_posts', postId)

  try {
    const newUpvotes = await runTransaction(db, async (transaction) => {
      const postDoc = await transaction.get(postRef)
      if (!postDoc.exists()) {
        throw "Document does not exist!"
      }

      const data = postDoc.data()
      let upvotedBy = data.upvoted_by || []
      let upvotes = data.upvotes || 0

      if (upvotedBy.includes(user.uid)) {
        // Rimuovi upvote
        upvotedBy = upvotedBy.filter(uid => uid !== user.uid)
        upvotes--
      } else {
        // Aggiungi upvote
        upvotedBy.push(user.uid)
        upvotes++
      }

      transaction.update(postRef, {
        upvotes,
        upvoted_by: upvotedBy
      })

      return upvotes
    })
    return newUpvotes
  } catch (e) {
    console.error("Errore toggle upvote:", e)
    throw e
  }
}

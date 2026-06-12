import { useEffect, useState } from 'react'
import StudentForm from './components/StudentForm'
import StudentList from './components/StudentList'
import { API_URL } from './constants'

export default function App() {
  // useState — Reactda eng asosiy state usuli. students o'zgarganda ekran qayta chiziladi.
  const [students, setStudents] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  const [search, setSearch] = useState('')

  // ─── READ: sahifa ochilganda talabalarni yuklash ───
  useEffect(() => {
    async function loadStudents() {
      try {
        setLoading(true)
        const response = await fetch(API_URL)
        if (!response.ok) throw new Error('Server javob bermadi')
        const data = await response.json()
        setStudents(data)
      } catch {
        setError('Xatolik yuz berdi')
      } finally {
        setLoading(false)
      }
    }

    loadStudents()
  }, []) // [] = faqat bir marta, sahifa ochilganda

  // ─── CREATE: yangi talaba qo'shish ───
  async function handleCreate({ name, course }) {
    try {
      setError(null)
      const response = await fetch(API_URL, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name,
          course,
          score: 0,
          active: true,
          createdAt: new Date().toISOString(),
        }),
      })
      if (!response.ok) throw new Error('Qo\'shilmadi')
      const newStudent = await response.json()

      // Eski ro'yxat + yangi talaba = yangi ro'yxat (spread operator)
      setStudents([...students, newStudent])
      return true
    } catch {
      setError('Xatolik yuz berdi')
      return false
    }
  }

  // ─── UPDATE: faol / nofaol holatini almashtirish ───
  async function handleToggleActive(id, active) {
    try {
      setError(null)
      const response = await fetch(`${API_URL}/${id}`, {
        method: 'PATCH',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ active }),
      })
      if (!response.ok) throw new Error('Yangilanmadi')
      const updated = await response.json()

      // id mos keladigan talabani yangilangan versiyasi bilan almashtiramiz
      setStudents(
        students.map((s) => (s.id === id ? updated : s))
      )
    } catch {
      setError('Xatolik yuz berdi')
    }
  }

  // ─── DELETE: talabani o'chirish ───
  async function handleDelete(id) {
    const ok = window.confirm('Rostdan ham o\'chirmoqchimisiz?')
    if (!ok) return

    try {
      setError(null)
      const response = await fetch(`${API_URL}/${id}`, { method: 'DELETE' })
      if (!response.ok) throw new Error('O\'chirilmadi')

      // id mos kelmaydiganlarni qoldiramiz = o'chirish
      setStudents(students.filter((s) => s.id !== id))
    } catch {
      setError('Xatolik yuz berdi')
    }
  }

  // Qidiruv — faqat ekranda ko'rsatish uchun, serverga so'rov yo'q
  const shownStudents = students.filter((s) =>
    s.name.toLowerCase().includes(search.toLowerCase())
  )

  return (
    <>
      <div className="bg-animation" aria-hidden="true">
        <span className="bg-blob bg-blob-1" />
        <span className="bg-blob bg-blob-2" />
        <span className="bg-blob bg-blob-3" />
      </div>

      <div className="app">
      <header className="header">
        <h1>Talabalar ro'yxati</h1>
        <p className="subtitle">React + json-server — CRUD o'rganish</p>
      </header>

      <main className="main">
        <StudentForm onSubmit={handleCreate} />

        <div className="search-box">
          <label htmlFor="search">Qidirish</label>
          <input
            id="search"
            type="search"
            placeholder="Ism bo'yicha..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
          />
        </div>

        {error && <p className="error-banner">{error}</p>}

        {loading ? (
          <p className="loading-message">Yuklanmoqda...</p>
        ) : (
          <StudentList
            students={shownStudents}
            onToggleActive={handleToggleActive}
            onDelete={handleDelete}
          />
        )}
      </main>
    </div>
    </>
  )
}

import { useState } from 'react'
import { COURSES } from '../constants'

export default function StudentForm({ onSubmit }) {
  const [name, setName] = useState('')
  const [course, setCourse] = useState(COURSES[0])

  async function handleSubmit(e) {
    e.preventDefault()
    if (!name.trim()) return

    const success = await onSubmit({ name: name.trim(), course })
    if (success) {
      setName('')
    }
  }

  return (
    <form className="student-form" onSubmit={handleSubmit}>
      <h2 className="section-title">Yangi talaba qo'shish</h2>
      <div className="form-row">
        <input
          type="text"
          placeholder="Ism va familiya"
          value={name}
          onChange={(e) => setName(e.target.value)}
        />
        <select
          value={course}
          onChange={(e) => setCourse(e.target.value)}
        >
          {COURSES.map((c) => (
            <option key={c} value={c}>
              {c}
            </option>
          ))}
        </select>
        <button type="submit">Qo'shish</button>
      </div>
    </form>
  )
}

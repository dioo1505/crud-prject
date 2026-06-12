// Bu komponent faqat ro'yxatni ko'rsatadi — mantiq App.jsx da
export default function StudentList({ students, onToggleActive, onDelete }) {
  if (students.length === 0) {
    return <p className="empty-message">Talabalar topilmadi.</p>
  }

  return (
    <div className="table-wrapper">
      <table className="student-table">
        <thead>
          <tr>
            <th>Ism</th>
            <th>Kurs</th>
            <th>Ball</th>
            <th>Holat</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          {students.map((student) => (
            <tr key={student.id} className={student.active ? '' : 'inactive'}>
              <td className="name-cell">{student.name}</td>
              <td>{student.course}</td>
              <td>{student.score}</td>
              <td>
                <button
                  type="button"
                  className={`status-toggle ${student.active ? 'active' : 'inactive'}`}
                  onClick={() => onToggleActive(student.id, !student.active)}
                >
                  {student.active ? 'Faol' : 'Nofaol'}
                </button>
              </td>
              <td>
                <button
                  type="button"
                  className="delete-button"
                  onClick={() => onDelete(student.id)}
                >
                  O'chirish
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

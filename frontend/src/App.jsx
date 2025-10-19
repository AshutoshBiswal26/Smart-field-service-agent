import { useState } from 'react'

function App() {
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)

  const handleAnalyze = async () => {
    setLoading(true)
    setError(null)
    
    try {
      const response = await fetch('http://localhost:8000/analyze', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({})
      })
      
      const data = await response.json()
      setResult(data)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <header className="bg-blue-600 text-white p-6 shadow-lg">
        <h1 className="text-3xl font-bold">Smart Field-Service Agent</h1>
        <p className="text-blue-100 mt-2">AI-Powered Equipment Diagnosis System</p>
      </header>

      <main className="container mx-auto p-6">
        <div className="bg-white rounded-lg shadow-md p-6 mb-6">
          <h2 className="text-xl font-semibold mb-4">Equipment Analysis</h2>
          <button
            onClick={handleAnalyze}
            disabled={loading}
            className="bg-blue-600 text-white px-6 py-3 rounded-lg hover:bg-blue-700 disabled:bg-gray-400 transition"
          >
            {loading ? 'Analyzing...' : 'Run Demo Analysis'}
          </button>
        </div>

        {error && (
          <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-6">
            Error: {error}
          </div>
        )}

        {result && (
          <div className="space-y-6">
            <div className="bg-white rounded-lg shadow-md p-6">
              <h3 className="text-xl font-semibold mb-4 text-red-600">Diagnosis</h3>
              <div className="space-y-2">
                <p><span className="font-semibold">Primary Fault:</span> {result.diagnosis.primary_fault}</p>
                <p><span className="font-semibold">Severity:</span> 
                  <span className={`ml-2 px-3 py-1 rounded ${
                    result.diagnosis.severity === 'CRITICAL' ? 'bg-red-100 text-red-800' : 'bg-yellow-100 text-yellow-800'
                  }`}>
                    {result.diagnosis.severity}
                  </span>
                </p>
                <p><span className="font-semibold">Confidence:</span> {(result.diagnosis.confidence_score * 100).toFixed(0)}%</p>
                <p><span className="font-semibold">Action:</span> {result.diagnosis.immediate_action}</p>
              </div>
            </div>

            <div className="bg-white rounded-lg shadow-md p-6">
              <h3 className="text-xl font-semibold mb-4 text-blue-600">Repair Instructions</h3>
              <p className="mb-4"><span className="font-semibold">Procedure:</span> {result.instructions.repair_procedure}</p>
              <p className="mb-4"><span className="font-semibold">Estimated Time:</span> {result.instructions.estimated_time}</p>
              <div className="space-y-2">
                {result.instructions.steps.slice(0, 5).map((step) => (
                  <div key={step.step_number} className="border-l-4 border-blue-500 pl-4 py-2">
                    <p className="font-semibold">Step {step.step_number}: {step.action}</p>
                    <p className="text-gray-600 text-sm">{step.details}</p>
                  </div>
                ))}
              </div>
            </div>

            <div className="bg-white rounded-lg shadow-md p-6">
              <h3 className="text-xl font-semibold mb-4 text-green-600">Required Parts</h3>
              <p className="mb-4"><span className="font-semibold">Total Cost:</span> ${result.inventory.total_cost.toFixed(2)}</p>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {result.inventory.required_parts.map((part) => (
                  <div key={part.part_number} className="border rounded p-4">
                    <p className="font-semibold">{part.name}</p>
                    <p className="text-sm text-gray-600">{part.part_number}</p>
                    <p className="text-sm">${part.price.toFixed(2)}</p>
                    <span className={`text-xs px-2 py-1 rounded ${
                      part.stock_status === 'In Stock' ? 'bg-green-100 text-green-800' : 'bg-yellow-100 text-yellow-800'
                    }`}>
                      {part.stock_status}
                    </span>
                  </div>
                ))}
              </div>
            </div>

            <div className="bg-white rounded-lg shadow-md p-6">
              <h3 className="text-xl font-semibold mb-4 text-purple-600">Executive Summary</h3>
              <p className="mb-4">{result.summary.executive_summary}</p>
              <p><span className="font-semibold">Priority:</span> {result.summary.priority}</p>
              <p><span className="font-semibold">Total Time:</span> {result.summary.estimated_total_time}</p>
            </div>
          </div>
        )}
      </main>
    </div>
  )
}

export default App

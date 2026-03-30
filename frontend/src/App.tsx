import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import './index.css';

const App: React.FC = () => {
  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        <Routes>
          <Route path="/" element={<div className="mobile-container py-8">
            <div className="text-center">
              <h1 className="text-4xl font-bold text-gray-900 mb-4">Requisition System</h1>
              <p className="text-lg text-gray-600 mb-8">Mobile-responsive role-based requisition management</p>
              <div className="bg-white rounded-lg shadow-md p-8 max-w-md mx-auto">
                <h2 className="text-2xl font-semibold text-gray-800 mb-4">Welcome!</h2>
                <p className="text-gray-600 mb-6">This system is being set up. The backend API and frontend components will be configured shortly.</p>
                <div className="space-y-3">
                  <div className="bg-green-50 border border-green-200 rounded-lg p-4">
                    <h3 className="font-medium text-green-800 mb-2">✅ Frontend Setup</h3>
                    <p className="text-sm text-green-700">React.js with Vite, TypeScript, and Tailwind CSS configured</p>
                  </div>
                  <div className="bg-blue-50 border border-blue-200 rounded-lg p-4">
                    <h3 className="font-medium text-blue-800 mb-2">🔄 Backend Setup</h3>
                    <p className="text-sm text-blue-700">Python FastAPI environment being prepared</p>
                  </div>
                </div>
              </div>
            </div>
          </div>} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </div>
    </Router>
  );
};

export default App;

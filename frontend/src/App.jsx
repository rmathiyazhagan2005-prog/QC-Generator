import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import { Home, Plus, Folder } from 'lucide-react';

// Import pages
import Dashboard from './pages/Dashboard';
import Generate from './pages/Generate';
import Projects from './pages/Projects';
import Project from './pages/Project';

// Import styles
import './styles/globals.css';

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
        {/* Navigation */}
        <nav className="bg-white shadow-lg">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="flex justify-between h-16">
              <div className="flex items-center">
                <Link to="/" className="flex items-center gap-2 text-2xl font-bold text-blue-600 hover:text-blue-800">
                  <span className="text-3xl">⚙️</span>
                  QC Generator
                </Link>
              </div>

              <div className="flex items-center gap-6">
                <NavLink to="/" icon={Home} label="Home" />
                <NavLink to="/generate" icon={Plus} label="Generate" />
                <NavLink to="/projects" icon={Folder} label="Projects" />
              </div>
            </div>
          </div>
        </nav>

        {/* Main Content */}
        <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/generate" element={<Generate />} />
            <Route path="/projects" element={<Projects />} />
            <Route path="/project/:id" element={<Project />} />
          </Routes>
        </main>

        {/* Footer */}
        <footer className="bg-gray-800 text-gray-300 mt-12">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
            <div className="grid md:grid-cols-4 gap-8 mb-8">
              <div>
                <h3 className="text-white font-bold mb-4">About</h3>
                <p className="text-sm">AI-powered quality control procedure generator for industrial products</p>
              </div>
              <div>
                <h3 className="text-white font-bold mb-4">Features</h3>
                <ul className="text-sm space-y-2">
                  <li><a href="#" className="hover:text-white">AI Generation</a></li>
                  <li><a href="#" className="hover:text-white">Export Options</a></li>
                  <li><a href="#" className="hover:text-white">Risk Analysis</a></li>
                </ul>
              </div>
              <div>
                <h3 className="text-white font-bold mb-4">Resources</h3>
                <ul className="text-sm space-y-2">
                  <li><a href="#" className="hover:text-white">Documentation</a></li>
                  <li><a href="#" className="hover:text-white">API Reference</a></li>
                  <li><a href="#" className="hover:text-white">Support</a></li>
                </ul>
              </div>
              <div>
                <h3 className="text-white font-bold mb-4">Legal</h3>
                <ul className="text-sm space-y-2">
                  <li><a href="#" className="hover:text-white">Privacy Policy</a></li>
                  <li><a href="#" className="hover:text-white">Terms of Service</a></li>
                  <li><a href="#" className="hover:text-white">Contact</a></li>
                </ul>
              </div>
            </div>
            <div className="border-t border-gray-700 pt-8 text-center text-sm">
              <p>&copy; 2024 AI Quality Control Procedure Generator. All rights reserved.</p>
            </div>
          </div>
        </footer>
      </div>
    </Router>
  );
}

function NavLink({ to, icon: Icon, label }) {
  return (
    <Link
      to={to}
      className="flex items-center gap-2 px-3 py-2 rounded-lg text-gray-700 hover:text-blue-600 hover:bg-blue-50 transition-colors"
    >
      <Icon className="w-5 h-5" />
      <span className="hidden sm:inline">{label}</span>
    </Link>
  );
}

export default App;

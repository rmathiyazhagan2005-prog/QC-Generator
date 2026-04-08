import React from 'react';
import { ArrowRight, Zap, FileText, BarChart3 } from 'lucide-react';
import { Button, Card } from '../components/common';
import { useNavigate } from 'react-router-dom';
import logo from '../assets/logo.svg';
import heroIllustration from '../assets/hero-illustration.svg';

export const Dashboard = () => {
  const navigate = useNavigate();

  const features = [
    {
      icon: Zap,
      title: 'AI-Powered Generation',
      description: 'Generate comprehensive QC procedures in seconds using advanced AI',
    },
    {
      icon: FileText,
      title: 'Professional Documentation',
      description: 'Export polished PDF and DOCX documents ready for compliance',
    },
    {
      icon: BarChart3,
      title: 'Risk Analysis',
      description: 'Identify and mitigate potential quality risks automatically',
    },
  ];

  return (
    <div className="space-y-12">
      {/* Hero Section */}
      <div className="text-center py-12">
        <div className="flex justify-center mb-6">
          <img src={logo} alt="QC AI Logo" className="w-24 h-24" />
        </div>
        <h1 className="text-5xl font-bold text-gray-800 mb-4">
          AI Quality Control Procedure Generator
        </h1>
        <div className="flex justify-center mb-8">
          <img src={heroIllustration} alt="Hero Illustration" className="w-full max-w-2xl" />
        </div>
        <p className="text-xl text-gray-600 mb-8 max-w-2xl mx-auto">
          Transform your product specifications into comprehensive, industry-standard quality
          control procedures using artificial intelligence.
        </p>
        <Button
          variant="primary"
          size="lg"
          onClick={() => navigate('/generate')}
          className="inline-flex items-center"
        >
          Generate QC Procedure
          <ArrowRight className="w-5 h-5 ml-2" />
        </Button>
      </div>

      {/* Features Grid */}
      <div className="grid md:grid-cols-3 gap-6">
        {features.map((feature, idx) => {
          const Icon = feature.icon;
          return (
            <Card key={idx} className="text-center">
              <Icon className="w-12 h-12 text-blue-600 mx-auto mb-4" />
              <h3 className="text-xl font-bold text-gray-800 mb-2">{feature.title}</h3>
              <p className="text-gray-600">{feature.description}</p>
            </Card>
          );
        })}
      </div>

      {/* CTA Section */}
      <Card className="bg-gradient-to-r from-blue-600 to-blue-800 text-white">
        <div className="text-center py-8">
          <h2 className="text-3xl font-bold mb-4">Ready to Streamline Your QC Process?</h2>
          <p className="mb-6 text-blue-100">
            Start generating professional QC procedures tailored to your products
          </p>
          <div className="flex gap-4 justify-center flex-wrap">
            <Button
              variant="primary"
              size="lg"
              className="bg-white text-blue-600 hover:bg-gray-100"
              onClick={() => navigate('/generate')}
            >
              Create New Project
            </Button>
            <Button
              variant="outline"
              size="lg"
              className="border-white text-white hover:bg-blue-700"
              onClick={() => navigate('/projects')}
            >
              View Projects
            </Button>
          </div>
        </div>
      </Card>

      {/* Stats Section */}
      <div className="grid md:grid-cols-4 gap-4">
        {[
          { number: '100+', label: 'Projects Generated' },
          { number: '50+', label: 'Industries Supported' },
          { number: '99%', label: 'Compliance Rate' },
          { number: '24/7', label: 'Available' },
        ].map((stat, idx) => (
          <Card key={idx} className="text-center">
            <div className="text-3xl font-bold text-blue-600 mb-2">{stat.number}</div>
            <div className="text-gray-600">{stat.label}</div>
          </Card>
        ))}
      </div>

      {/* Footer Info */}
      <Card className="bg-gray-50">
        <h3 className="text-xl font-bold text-gray-800 mb-4">How It Works</h3>
        <ol className="space-y-3">
          <li className="flex gap-3">
            <span className="flex-shrink-0 w-8 h-8 bg-blue-600 text-white rounded-full flex items-center justify-center font-bold">1</span>
            <div>
              <strong>Enter Product Details</strong>
              <p className="text-gray-600 text-sm">Provide specifications, manufacturing process, and regulations</p>
            </div>
          </li>
          <li className="flex gap-3">
            <span className="flex-shrink-0 w-8 h-8 bg-blue-600 text-white rounded-full flex items-center justify-center font-bold">2</span>
            <div>
              <strong>AI Generation</strong>
              <p className="text-gray-600 text-sm">Our AI creates comprehensive QC procedures in seconds</p>
            </div>
          </li>
          <li className="flex gap-3">
            <span className="flex-shrink-0 w-8 h-8 bg-blue-600 text-white rounded-full flex items-center justify-center font-bold">3</span>
            <div>
              <strong>Review & Export</strong>
              <p className="text-gray-600 text-sm">Review results and export as PDF, DOCX, or JSON</p>
            </div>
          </li>
        </ol>
      </Card>
    </div>
  );
};

export default Dashboard;

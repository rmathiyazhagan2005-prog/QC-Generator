import React, { useState } from 'react';
import {
  FileText,
  CheckList,
  LineChart,
  AlertTriangle,
  Download,
  Copy,
  Edit2,
} from 'lucide-react';
import { Button, Card } from './common';
import { useExport } from '../hooks/useApi';
import { downloadFile, downloadBlob } from '../utils/fileHelpers';

const ResultTabs = {
  PROCEDURES: 'procedures',
  CHECKLISTS: 'checklists',
  TESTING: 'testing',
  COMPLIANCE: 'compliance',
  RISK: 'risk',
};

export const ResultsDisplay = ({ project }) => {
  const [activeTab, setActiveTab] = useState(ResultTabs.PROCEDURES);
  const [editingItem, setEditingItem] = useState(null);
  const { exportPDF, exportDOCX, loading: exporting } = useExport();

  const output = project?.generated_output || {};

  const handleExportPDF = async () => {
    try {
      const blob = await exportPDF(project._id);
      downloadBlob(blob, `${project.product_name}.pdf`);
    } catch (err) {
      console.error('PDF export failed:', err);
    }
  };

  const handleExportDOCX = async () => {
    try {
      const blob = await exportDOCX(project._id);
      downloadBlob(blob, `${project.product_name}.docx`);
    } catch (err) {
      console.error('DOCX export failed:', err);
    }
  };

  const handleExportJSON = () => {
    const dataStr = JSON.stringify(output, null, 2);
    const blob = new Blob([dataStr], { type: 'application/json' });
    downloadFile(blob, `${project.product_name}.json`);
  };

  const handleCopyToClipboard = (text) => {
    navigator.clipboard.writeText(text);
  };

  const TabButton = ({ id, label, icon: Icon }) => (
    <button
      onClick={() => setActiveTab(id)}
      className={`flex items-center gap-2 px-4 py-2 font-medium rounded-lg transition-colors ${
        activeTab === id
          ? 'bg-blue-600 text-white'
          : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
      }`}
    >
      <Icon className="w-5 h-5" />
      {label}
    </button>
  );

  const TableSection = ({ title, data, columns }) => (
    <div className="mb-8">
      <h3 className="text-xl font-bold text-gray-800 mb-4">{title}</h3>
      <div className="overflow-x-auto">
        <table className="w-full border-collapse">
          <thead>
            <tr className="bg-blue-50">
              {columns.map((col) => (
                <th
                  key={col}
                  className="border border-gray-300 px-4 py-3 text-left font-semibold text-gray-700"
                >
                  {col}
                </th>
              ))}
              <th className="border border-gray-300 px-4 py-3 text-center font-semibold text-gray-700">
                Actions
              </th>
            </tr>
          </thead>
          <tbody>
            {data?.map((item, idx) => (
              <tr key={idx} className={idx % 2 === 0 ? 'bg-white' : 'bg-gray-50'}>
                {columns.map((col) => (
                  <td
                    key={col}
                    className="border border-gray-300 px-4 py-3 text-gray-800"
                  >
                    {item[col.toLowerCase().replace(/\s+/g, '_')] ||
                      item[col.toLowerCase()] ||
                      '—'}
                  </td>
                ))}
                <td className="border border-gray-300 px-4 py-3 text-center">
                  <button
                    onClick={() =>
                      handleCopyToClipboard(JSON.stringify(item))
                    }
                    className="text-blue-600 hover:text-blue-800"
                    title="Copy to clipboard"
                  >
                    <Copy className="w-4 h-4" />
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );

  return (
    <div className="space-y-6">
      {/* Header */}
      <Card className="border-b-4 border-blue-600">
        <div>
          <h1 className="text-4xl font-bold text-gray-800">{project.product_name}</h1>
          <p className="text-gray-600 mt-2">
            Category: <span className="font-semibold">{project.category}</span> | Risk Level:{' '}
            <span className="font-semibold uppercase text-red-600">{project.risk_level}</span>
          </p>
        </div>
      </Card>

      {/* Export Buttons */}
      <Card>
        <h3 className="text-lg font-bold mb-4 flex items-center gap-2">
          <Download className="w-5 h-5" />
          Export Results
        </h3>
        <div className="flex flex-wrap gap-3">
          <Button
            variant="primary"
            onClick={handleExportPDF}
            loading={exporting}
          >
            Export as PDF
          </Button>
          <Button
            variant="primary"
            onClick={handleExportDOCX}
            loading={exporting}
          >
            Export as DOCX
          </Button>
          <Button variant="secondary" onClick={handleExportJSON}>
            Export as JSON
          </Button>
        </div>
      </Card>

      {/* Tabs */}
      <Card>
        <div className="flex flex-wrap gap-2 mb-6 border-b pb-4">
          <TabButton
            id={ResultTabs.PROCEDURES}
            label="Procedures"
            icon={FileText}
          />
          <TabButton
            id={ResultTabs.CHECKLISTS}
            label="Checklists"
            icon={CheckList}
          />
          <TabButton
            id={ResultTabs.TESTING}
            label="Testing"
            icon={LineChart}
          />
          <TabButton
            id={ResultTabs.COMPLIANCE}
            label="Compliance"
            icon={AlertTriangle}
          />
          <TabButton id={ResultTabs.RISK} label="Risk Analysis" icon={AlertTriangle} />
        </div>

        {/* Tab Content */}
        <div className="mt-6">
          {activeTab === ResultTabs.PROCEDURES && (
            <TableSection
              title="Quality Control Procedures"
              data={output.quality_control_procedures}
              columns={['Step', 'Description', 'Tools Required']}
            />
          )}

          {activeTab === ResultTabs.CHECKLISTS && (
            <TableSection
              title="Inspection Checklists"
              data={output.inspection_checklists}
              columns={['Item', 'Criteria', 'Method']}
            />
          )}

          {activeTab === ResultTabs.TESTING && (
            <TableSection
              title="Testing Protocols"
              data={output.testing_protocols}
              columns={['Test Name', 'Procedure', 'Expected Result']}
            />
          )}

          {activeTab === ResultTabs.COMPLIANCE && (
            <TableSection
              title="Compliance Requirements"
              data={output.compliance_requirements}
              columns={['Standard', 'Requirement', 'Status']}
            />
          )}

          {activeTab === ResultTabs.RISK && (
            <TableSection
              title="Risk Analysis"
              data={output.risk_analysis}
              columns={['Risk', 'Impact', 'Mitigation']}
            />
          )}
        </div>
      </Card>
    </div>
  );
};

export default ResultsDisplay;

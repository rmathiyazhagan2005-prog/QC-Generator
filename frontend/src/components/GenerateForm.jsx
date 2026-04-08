import React, { useState } from 'react';
import { Zap } from 'lucide-react';
import { Button, Input, Textarea, Select, Card, ErrorAlert, SuccessAlert, LoadingSpinner } from './common';
import { useGenerateQC } from '../hooks/useApi';

const CATEGORIES = [
  { value: 'electronics', label: 'Electronics' },
  { value: 'pharmaceuticals', label: 'Pharmaceuticals' },
  { value: 'food_beverage', label: 'Food & Beverage' },
  { value: 'automotive', label: 'Automotive' },
  { value: 'medical_devices', label: 'Medical Devices' },
  { value: 'textiles', label: 'Textiles' },
  { value: 'chemicals', label: 'Chemicals' },
  { value: 'other', label: 'Other' },
];

const RISK_LEVELS = [
  { value: 'low', label: 'Low' },
  { value: 'medium', label: 'Medium' },
  { value: 'high', label: 'High' },
  { value: 'critical', label: 'Critical' },
];

export const GenerateForm = ({ onSuccess }) => {
  const [formData, setFormData] = useState({
    product_name: '',
    category: '',
    specifications: '',
    manufacturing_process: '',
    regulations: '',
    risk_level: 'medium',
  });
  const [errors, setErrors] = useState({});
  const [successMessage, setSuccessMessage] = useState('');
  const { generate, loading, error } = useGenerateQC();

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({ ...prev, [name]: value }));
    // Clear error for this field
    if (errors[name]) {
      setErrors((prev) => ({ ...prev, [name]: '' }));
    }
  };

  const validateForm = () => {
    const newErrors = {};
    if (!formData.product_name.trim()) newErrors.product_name = 'Product name is required';
    if (!formData.category) newErrors.category = 'Category is required';
    if (!formData.specifications.trim()) newErrors.specifications = 'Specifications are required';
    if (!formData.manufacturing_process.trim()) newErrors.manufacturing_process = 'Manufacturing process is required';
    if (!formData.regulations.trim()) newErrors.regulations = 'Regulations are required';
    return newErrors;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const newErrors = validateForm();

    if (Object.keys(newErrors).length > 0) {
      setErrors(newErrors);
      return;
    }

    try {
      const result = await generate(formData);
      setSuccessMessage('QC procedures generated successfully!');
      setFormData({
        product_name: '',
        category: '',
        specifications: '',
        manufacturing_process: '',
        regulations: '',
        risk_level: 'medium',
      });
      setErrors({});
      
      // Call parent success handler
      if (onSuccess) {
        setTimeout(() => onSuccess(result.data.project_id), 1500);
      }
    } catch (err) {
      setErrors({ submit: err.message });
    }
  };

  if (loading) {
    return <LoadingSpinner message="Generating QC procedures..." />;
  }

  return (
    <Card className="max-w-3xl mx-auto">
      <div className="mb-6">
        <h2 className="text-3xl font-bold text-gray-800 flex items-center gap-2">
          <Zap className="w-8 h-8 text-yellow-500" />
          Generate QC Procedures
        </h2>
        <p className="text-gray-600 mt-2">
          Fill in your product details and we'll generate comprehensive quality control procedures using AI.
        </p>
      </div>

      {error && <ErrorAlert message={error} />}
      {errors.submit && <ErrorAlert message={errors.submit} />}
      {successMessage && (
        <SuccessAlert
          message={successMessage}
          onDismiss={() => setSuccessMessage('')}
        />
      )}

      <form onSubmit={handleSubmit} className="space-y-4">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <Input
            label="Product Name"
            name="product_name"
            value={formData.product_name}
            onChange={handleChange}
            placeholder="e.g., Industrial Pump"
            error={errors.product_name}
          />
          <Select
            label="Category"
            name="category"
            value={formData.category}
            onChange={handleChange}
            options={CATEGORIES}
            error={errors.category}
          />
        </div>

        <Textarea
          label="Product Specifications"
          name="specifications"
          value={formData.specifications}
          onChange={handleChange}
          placeholder="Describe the technical specifications of your product..."
          rows={4}
          error={errors.specifications}
        />

        <Textarea
          label="Manufacturing Process"
          name="manufacturing_process"
          value={formData.manufacturing_process}
          onChange={handleChange}
          placeholder="Describe the manufacturing process step by step..."
          rows={4}
          error={errors.manufacturing_process}
        />

        <Textarea
          label="Applicable Regulations"
          name="regulations"
          value={formData.regulations}
          onChange={handleChange}
          placeholder="e.g., ISO 9001, FDA 21 CFR, RoHS, CE Marking..."
          rows={3}
          error={errors.regulations}
        />

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <Select
            label="Risk Level"
            name="risk_level"
            value={formData.risk_level}
            onChange={handleChange}
            options={RISK_LEVELS}
            error={errors.risk_level}
          />
        </div>

        <div className="flex gap-4 pt-6">
          <Button
            type="submit"
            variant="primary"
            size="lg"
            loading={loading}
            className="flex-1"
          >
            <Zap className="w-4 h-4" />
            Generate QC Procedures
          </Button>
        </div>
      </form>
    </Card>
  );
};

export default GenerateForm;

"""
Google Gemini AI Integration Service
"""
import os
import json
import google.generativeai as genai
from typing import Dict, Any
from dotenv import load_dotenv
import logging

load_dotenv()

logger = logging.getLogger(__name__)

class GeminiService:
    """Service for Gemini AI API calls"""
    
    def __init__(self):
        """Initialize Gemini client"""
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-pro')
        self.safety_settings = [
            {
                "category": "HARM_CATEGORY_HARASSMENT",
                "threshold": "BLOCK_MEDIUM_AND_ABOVE"
            },
            {
                "category": "HARM_CATEGORY_HATE_SPEECH",
                "threshold": "BLOCK_MEDIUM_AND_ABOVE"
            },
            {
                "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
                "threshold": "BLOCK_MEDIUM_AND_ABOVE"
            },
            {
                "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
                "threshold": "BLOCK_MEDIUM_AND_ABOVE"
            }
        ]

    def _build_prompt(self, product_details: Dict[str, str]) -> str:
        """Build structured prompt for Gemini"""
        
        prompt = f"""You are a senior quality assurance engineer and regulatory expert. Based on the given product details, generate a complete and industry-standard quality control system.

Product Information:
- Product Name: {product_details.get('product_name', 'N/A')}
- Category: {product_details.get('category', 'N/A')}
- Specifications: {product_details.get('specifications', 'N/A')}
- Manufacturing Process: {product_details.get('manufacturing_process', 'N/A')}
- Applicable Regulations: {product_details.get('regulations', 'N/A')}
- Risk Level: {product_details.get('risk_level', 'Medium')}

Please generate a comprehensive quality control system in the following JSON format:

{{
    "quality_control_procedures": [
        {{
            "step": "string - procedure step number/name",
            "description": "string - detailed description of the procedure",
            "tools_required": "string - tools, equipment, or software needed"
        }}
    ],
    "inspection_checklists": [
        {{
            "item": "string - what to inspect",
            "criteria": "string - acceptance criteria",
            "method": "string - inspection method"
        }}
    ],
    "testing_protocols": [
        {{
            "test_name": "string - name of the test",
            "procedure": "string - step-by-step procedure",
            "expected_result": "string - expected test result"
        }}
    ],
    "compliance_requirements": [
        {{
            "standard": "string - regulatory standard (e.g., ISO 9001)",
            "requirement": "string - specific requirement",
            "status": "string - Mandatory/Recommended"
        }}
    ],
    "risk_analysis": [
        {{
            "risk": "string - potential risk",
            "impact": "string - impact if risk occurs",
            "mitigation": "string - mitigation strategy"
        }}
    ]
}}

Generate realistic, industry-standard procedures based on the product category and regulations. Return ONLY valid JSON, no additional text."""

        return prompt

    async def generate_qc_procedures(self, product_details: Dict[str, str]) -> Dict[str, Any]:
        """
        Generate QC procedures using Gemini AI
        
        Args:
            product_details: Dictionary with product information
            
        Returns:
            Dictionary with generated QC output
        """
        try:
            prompt = self._build_prompt(product_details)
            
            logger.info(f"Generating QC procedures for: {product_details.get('product_name')}")
            
            response = self.model.generate_content(
                prompt,
                safety_settings=self.safety_settings
            )
            
            # Extract JSON from response
            response_text = response.text
            
            # Remove markdown code blocks if present
            if response_text.startswith("```json"):
                response_text = response_text[7:]  # Remove ```json
            if response_text.startswith("```"):
                response_text = response_text[3:]  # Remove ```
            if response_text.endswith("```"):
                response_text = response_text[:-3]  # Remove trailing ```
            
            response_text = response_text.strip()
            
            # Parse JSON response
            generated_output = json.loads(response_text)
            
            logger.info(f"✓ Successfully generated QC procedures")
            
            return generated_output
            
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse Gemini response as JSON: {e}")
            raise ValueError(f"AI response was not valid JSON: {str(e)}")
        except Exception as e:
            logger.error(f"Error calling Gemini API: {e}")
            raise

# Singleton instance
_gemini_service: GeminiService = None

def get_gemini_service() -> GeminiService:
    """Get or create Gemini service instance"""
    global _gemini_service
    if _gemini_service is None:
        _gemini_service = GeminiService()
    return _gemini_service

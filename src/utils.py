"""Módulo de utilidades compartidas para AUDITOR SENIOR BOLIVIA"""

import logging
import uuid
from datetime import datetime
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)


class AuditorUtils:
    """Utilidades para auditoría"""
    
    @staticmethod
    def generate_reference_number(prefix: str = "ASB") -> str:
        """Genera número de referencia único"""
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        unique_id = str(uuid.uuid4())[:8].upper()
        return f"{prefix}-{timestamp}-{unique_id}"
    
    @staticmethod
    def get_timestamp() -> str:
        """Obtiene timestamp actual"""
        return datetime.now().isoformat()
    
    @staticmethod
    def format_currency(value: float, currency: str = "Bs.") -> str:
        """Formatea valor como moneda"""
        return f"{currency} {value:,.2f}"
    
    @staticmethod
    def format_percentage(value: float, decimals: int = 2) -> str:
        """Formatea valor como porcentaje"""
        return f"{value:.{decimals}f}%"
    
    @staticmethod
    def calculate_variance(actual: float, budget: float) -> float:
        """Calcula varianza porcentual"""
        if budget == 0:
            return 0
        return ((actual - budget) / budget) * 100


class RiskLevel:
    """Clasificación de niveles de riesgo"""
    
    @staticmethod
    def get_risk_level(score: float) -> str:
        """Obtiene nivel de riesgo basado en score"""
        if score < 33:
            return "Bajo"
        elif score < 66:
            return "Medio"
        elif score < 85:
            return "Alto"
        else:
            return "Crítico"


class NormativaReference:
    """Referencias a normativa boliviana e internacional"""
    
    NORMATIVA = {
        "LEY_843": "Ley 843 - Decreto Supremo de 1961",
        "CODIGO_TRIBUTARIO": "Código Tributario Boliviano",
        "CODIGO_COMERCIO": "Código de Comercio Boliviano",
        "LEY_TRABAJO": "Ley General del Trabajo",
        "NIA_200": "NIA 200 - Objetivos Generales del Auditor",
        "NIA_315": "NIA 315 - Evaluación de Riesgos",
        "NIA_700": "NIA 700 - Opinión de Auditoría",
        "COSO_2013": "COSO 2013 - Control Interno",
        "NIIF": "Normas Internacionales de Información Financiera",
    }
    
    @staticmethod
    def get_normativa_reference(code: str) -> str:
        """Obtiene descripción de normativa"""
        return NormativaReference.NORMATIVA.get(code, "Referencia no encontrada")
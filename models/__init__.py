"""
Models package for G3 Simple System (Compatible avec base de données originale)
"""

from .enqueteur import Enqueteur, EnqueteurCreate
from .recensement import Recensement, RecensementCreate
from .exploitation_surface import ExploitationSurface, ExploitationSurfaceCreate
from .culture import Culture, CultureCreate, TypeCulture, TypeCultureCreate
from .arbre import Arbre, ArbreCreate, TypeArbre, TypeArbreCreate
from .superficie import Superficie, SuperficieCreate, TypeSuperficie, TypeSuperficieCreate

__all__ = [
    "Enqueteur", "EnqueteurCreate",
    "Recensement", "RecensementCreate", 
    "ExploitationSurface", "ExploitationSurfaceCreate",
    "Culture", "CultureCreate", "TypeCulture", "TypeCultureCreate",
    "Arbre", "ArbreCreate", "TypeArbre", "TypeArbreCreate",
    "Superficie", "SuperficieCreate", "TypeSuperficie", "TypeSuperficieCreate"
]

from typing import Dict, List, Optional, Tuple
import re


class LootItem:
    def __init__(self, display_name: str):
        # Core attributes
        self.display_name = display_name
        self.name = self._normalize_name(display_name)

        # Initialize attributes
        self.rarity = None
        self.sell_price = None
        self.stack_size = None
        self.can_be_found_in = None
        self.weight = None  # Not in current table but keeping for future

        # Recycling/Salvaging
        self.recycles_into = []  # List of tuples: (item_name, quantity)
        self.salvages_into = []  # For future expansion

        # Trading (to be populated from trader pages later)
        self.trades_consumed_by = []
        self.trades_produced_by = []

        # Crafting/Usage
        self.crafting_outputs = []  # Recipes where this is ingredient
        self.crafting_sources = []  # Recipes that produce this item
        self.workbench_upgrades = []  # Workshop upgrades this enables
        self.required_by_quests = []  # Quest names that need this

        # Parsing metadata
        self.parsing_errors = []  # Track any issues during parsing
        self.confidence_score = 1.0  # 1.0 = perfect parse, lower = issues

    def _normalize_name(self, display_name: str) -> str:
        """Convert display name to normalized form (lowercase, underscores)"""
        # Remove special characters, convert to lowercase, replace spaces with underscores
        name = re.sub(r'[^a-zA-Z0-9\s]', '', display_name)
        name = name.lower().strip()
        name = re.sub(r'\s+', '_', name)
        return name

    def add_parsing_error(self, field: str, error: str):
        """Record a parsing error for this item"""
        self.parsing_errors.append({"field": field, "error": error})
        # Reduce confidence score for each error
        self.confidence_score = max(0.0, self.confidence_score - 0.1)

    def to_dict(self) -> Dict:
        """Convert to dictionary for JSON serialization"""
        return {
            "name": self.name,
            "display_name": self.display_name,
            "rarity": self.rarity,
            "sell_price": self.sell_price,
            "stack_size": self.stack_size,
            "can_be_found_in": self.can_be_found_in,
            "weight": self.weight,
            "recycles_into": self.recycles_into,
            "salvages_into": self.salvages_into,
            "trades_consumed_by": self.trades_consumed_by,
            "trades_produced_by": self.trades_produced_by,
            "crafting_outputs": self.crafting_outputs,
            "crafting_sources": self.crafting_sources,
            "workbench_upgrades": self.workbench_upgrades,
            "required_by_quests": self.required_by_quests,
            "parsing_errors": self.parsing_errors,
            "confidence_score": self.confidence_score
        }

    def __repr__(self):
        return f"LootItem(name='{self.name}', rarity={self.rarity}, price={self.sell_price})"
#!/usr/bin/env python3
"""
Layer architecture linter for the quiz tracker project.

Validates that source files:
1. Live in layer directories
2. Respect forward dependency import rules
3. Do not exceed 300 lines
"""

import ast
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple


LAYER_ORDER = ['types', 'config', 'repo', 'service', 'runtime', 'ui', 'providers', 'utils']

# Define allowed imports per layer (layer_name -> set of allowed layers)
LAYER_IMPORT_RULES: Dict[str, Set[str]] = {
    'types': {'types'},
    'config': {'types', 'config'},
    'repo': {'types', 'config', 'repo'},
    'service': {'types', 'config', 'repo', 'providers', 'service'},
    'runtime': {'types', 'config', 'repo', 'service', 'providers', 'runtime'},
    'ui': {'types', 'config', 'service', 'runtime', 'providers', 'ui'},
    'providers': {'types', 'config', 'utils', 'providers'},
    'utils': {'utils'},
}

MAX_LINES = 300
SRC_DIR = Path(__file__).parent / 'src'


def get_file_layer(file_path: Path) -> str | None:
    """Determine which layer a file belongs to based on its path."""
    try:
        rel_path = file_path.relative_to(SRC_DIR)
        parts = rel_path.parts
        if parts and parts[0] in LAYER_ORDER:
            return parts[0]
    except ValueError:
        pass
    return None


def get_imported_layers(node: ast.AST, current_layer: str) -> List[Tuple[str, int]]:
    """Extract imported layers from an import statement node."""
    imported_layers = []
    
    if isinstance(node, ast.Import):
        for alias in node.names:
            module_name = alias.name.split('.')[0]
            if module_name in LAYER_ORDER:
                imported_layers.append((module_name, node.lineno))
    
    elif isinstance(node, ast.ImportFrom):
        if node.module:
            module_name = node.module.split('.')[0]
            if module_name in LAYER_ORDER:
                imported_layers.append((module_name, node.lineno))
    
    return imported_layers


def check_file_lines(file_path: Path) -> List[str]:
    """Check if file exceeds maximum line count."""
    violations = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            if len(lines) > MAX_LINES:
                violations.append(
                    f"{file_path}:{len(lines)}: File exceeds {MAX_LINES} lines limit. "
                    f"Remove {len(lines) - MAX_LINES} lines or refactor."
                )
    except Exception:
        pass
    return violations


def check_file_imports(file_path: Path, current_layer: str) -> List[str]:
    """Check if imports respect layer dependency rules."""
    violations = []
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            source = f.read()
        
        tree = ast.parse(source)
        
        for node in ast.walk(tree):
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                imported_layers = get_imported_layers(node, current_layer)
                
                for imported_layer, line_num in imported_layers:
                    allowed_layers = LAYER_IMPORT_RULES[current_layer]
                    
                    if imported_layer not in allowed_layers:
                        violations.append(
                            f"{file_path}:{line_num}: Invalid import '{imported_layer}' in {current_layer}. "
                            f"{current_layer} can only import from: {', '.join(sorted(allowed_layers))}. "
                            f"Remove or refactor this import."
                        )
    except SyntaxError as e:
        violations.append(
            f"{file_path}:{e.lineno or 1}: Syntax error - {e.msg}. "
            f"Fix syntax error before linting."
        )
    except Exception:
        pass
    
    return violations


def find_all_source_files(src_dir: Path) -> List[Path]:
    """Find all Python source files in the src directory."""
    source_files = []
    
    for py_file in src_dir.rglob('*.py'):
        if py_file.name.startswith('.'):
            continue
        source_files.append(py_file)
    
    return source_files


def lint() -> List[str]:
    """Run all lint checks and return list of violations."""
    violations = []
    
    if not SRC_DIR.exists():
        violations.append(f"Source directory not found: {SRC_DIR}")
        return violations
    
    source_files = find_all_source_files(SRC_DIR)
    
    for file_path in source_files:
        layer = get_file_layer(file_path)
        
        if layer is None:
            violations.append(
                f"{file_path}:1: File outside layer directory. "
                f"Move file to src/<layer>/ where layer is one of: {', '.join(LAYER_ORDER)}."
            )
            continue
        
        violations.extend(check_file_lines(file_path))
        violations.extend(check_file_imports(file_path, layer))
    
    return violations


def main() -> int:
    """Main entry point for the linter."""
    violations = lint()
    
    if violations:
        print("Layer architecture lint failed:\n")
        for v in violations:
            print(f"  {v}")
        print(f"\n{len(violations)} violation(s) found.")
        return 1
    
    print("Layer architecture lint passed.")
    return 0


if __name__ == '__main__':
    sys.exit(main())

"""Align the supplied DBIZ2 workbook with the current Markdown submission.

Preserves the original W0-W5 calculations and adds a clearly separated
submission reconciliation. Run with Python/openpyxl from the repository root.
"""

from copy import copy
from pathlib import Path
import re

from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font, PatternFill


import os
os.chdir(Path(__file__).resolve().parent.parent)
PATH = Path('docs/function-list/FL-Cost Workshop Group G.xlsx')
book = load_workbook(PATH)

# W0/W1/W3 already contain the three documented cross-review repairs. Close
# the W5 question register so it agrees with w5-handover.md §4.
handover = book['W5_Handover']
handover['A149'] = '4. Submission decision register (resolved; see design-baseline.md and w5-handover.md §4)'
handover['B150'] = 'Decision in current submission'
handover['C150'] = 'Status'
handover['D150'] = 'Owning feature'
handover['E150'] = 'Trace'
decisions = [
    ('0.90 is a versioned team routing threshold; exactly 0.90 enters the manual branch.', 'F-02', 'D-09'),
    ('LGSP is a daily versioned snapshot, valid at most 26 h; absent/stale data enters review. FR-02-04 remains Could.', 'F-02', 'D-10'),
    ('HPC_REVIEWER decides category; HPC_OPERATOR assigns. S-F02-01 and S-F02-02 are in the 5-screen release addition.', 'F-02', 'D-01, D-03'),
    ('Police receives every missing case; an ordinary incident only when police_required is set.', 'F-03', 'D-14'),
    ('2,000 reports/year is a business-case coverage assumption, not a system capacity limit.', 'F-01', 'A-20'),
    ('Bottom-up 268 base h is the sizing method; the -39.5% function-point variance remains REVIEW.', 'All', 'A-21'),
    ('Base running cost is 20% of build; 16.8m VND/year is a sensitivity case.', 'F-05', 'A-22'),
]
for row, (decision, feature, trace) in enumerate(decisions, 151):
    handover.cell(row, 1, row - 150)
    handover.cell(row, 2, decision)
    handover.cell(row, 3, 'Resolved for DBIZ2 design')
    handover.cell(row, 4, feature)
    handover.cell(row, 5, trace)
    handover.cell(row, 2).alignment = Alignment(wrap_text=True, vertical='top')
    handover.row_dimensions[row].height = 43
handover.column_dimensions['B'].width = max(handover.column_dimensions['B'].width or 0, 57)

# The original 19 L2 / 31 L3 W1 estimate is still the class exercise baseline.
# This new sheet maps the post-workbook design additions and keeps the
# unestimated OC-01/02 adapters visible instead of implying free delivery.
if 'Submission_Alignment' in book:
    del book['Submission_Alignment']
sheet = book.create_sheet('Submission_Alignment', 1)
sheet.append(['DBIZ2 submission alignment — Markdown design is authoritative'])
sheet.append(['Checked against design-baseline.md, operational-closures.md, screen-list.md and w5-handover.md (04/12/2026).'])
sheet.append(['Metric / item', 'Value', 'Unit / status', 'Source in current documents', 'Interpretation'])
rows = [
    ['Source use cases', 17, 'UC', 'README.md; w0-scope.md', 'UC-01…UC-17, unchanged'],
    ['Source functions', 19, 'L2', 'README.md; w1-function-list.md', 'Historical course function list'],
    ['Source work items', 31, 'L3', 'README.md; w1-function-list.md', 'Historical FE/BE/INT breakdown'],
    ['Must + Should original estimate', '=W5_Handover!B10', 'person-hours', 'w5-handover.md §1', '196.8 h; excludes later screen and adapter work'],
    ['Must + Should original cost', '=W5_Handover!C10', 'VND', 'w5-handover.md §1', '57,640,000 VND; historical NPV input'],
    ['Five added module screens', 10, 'person-hours', 'screen-list.md §release plan', '2 h × 5 screens; team estimate'],
    ['Five added module screens cost', 2000000, 'VND', 'screen-list.md §release plan', 'Junior 200,000 VND/h × 10 h; team estimate'],
    ['Documented Release 1 subtotal', '=B7+B9', 'person-hours', 'screen-list.md §release plan', '206.8 h before OC-01/02 adapters'],
    ['OC-01 public-alert approval adapter', 'TBD', 'not estimated', 'operational-closures.md §OC-01', 'API/client connection required; excluded from subtotal'],
    ['OC-02 operator queue adapter', 'TBD', 'not estimated', 'operational-closures.md §OC-02', 'API/client connection required; excluded from subtotal'],
    ['Remaining capacity before adapters', '=Parameters!B45-B11', 'person-hours', 'screen-list.md §release plan', '33.2 h is provisional, not free headroom'],
    ['Full Could ceiling (historical)', '=W5_Handover!B11', 'person-hours', 'w5-handover.md §1', '237.4 h; cannot be combined with screen/adapter additions under 240 h'],
    ['Business-case report volume', '=CashFlow_NPV!B10', 'reports/year', 'w5-handover.md §4; assumptions.md A-20', 'Scenario input, not observed module demand'],
    ['AI auto-route threshold', 0.9, 'strictly above', 'design-baseline.md D-09', 'Exactly 0.90 enters manual branch'],
    ['LGSP snapshot maximum age', 26, 'hours', 'design-baseline.md D-10', 'Optional Could feature; stale/absent goes to reviewer'],
    ['Approval and queue external clients', 'DEPENDENCY', 'unverified', 'operational-closures.md §Trace and ownership', 'Specified contracts do not prove existing HPC clients'],
]
for row in rows:
    sheet.append(row)
for cell in sheet[3]:
    cell.fill = PatternFill('solid', fgColor='123A68')
    cell.font = Font(color='FFFFFF', bold=True)
for row in sheet.iter_rows(min_row=4, max_col=5):
    for cell in row:
        cell.alignment = Alignment(wrap_text=True, vertical='top')
    sheet.row_dimensions[row[0].row].height = 33
for col, width in {'A': 37, 'B': 27, 'C': 22, 'D': 43, 'E': 72}.items():
    sheet.column_dimensions[col].width = width
sheet.freeze_panes = 'A4'
sheet.auto_filter.ref = f'A3:E{sheet.max_row}'
sheet['B8'].number_format = '#,##0'
sheet['B10'].number_format = '#,##0'
for address in ('B7', 'B9', 'B11', 'B14', 'B15'):
    sheet[address].number_format = '0.0'

# Carry the complete current decision and assumption registers into the
# workbook, so a reviewer reading Excel alone sees the same design authority.
for title, source, prefix, headings in [
    ('Design_Decisions', Path('docs/architecture/design-baseline.md'), 'D-', ['ID', 'Final design decision', 'Trace / reason']),
    ('Assumptions_Current', Path('docs/project/assumptions.md'), 'A-', ['ID', 'Assumption', 'Reason', 'Used in']),
]:
    if title in book:
        del book[title]
    dest = book.create_sheet(title)
    dest.append([f'Source: {source.as_posix()} — Markdown authoritative'])
    dest.append(headings)
    for line in source.read_text(encoding='utf-8').splitlines():
        if not re.match(rf'^\| {prefix}\d\d \|', line):
            continue
        values = [part.strip() for part in line.strip().strip('|').split('|')]
        dest.append(values[:len(headings)])
    for cell in dest[2]:
        cell.fill = PatternFill('solid', fgColor='123A68')
        cell.font = Font(color='FFFFFF', bold=True)
    for row in dest.iter_rows(min_row=3):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical='top')
        dest.row_dimensions[row[0].row].height = 57 if title == 'Design_Decisions' else 43
    dest.column_dimensions['A'].width = 11
    dest.column_dimensions['B'].width = 110
    dest.column_dimensions['C'].width = 73
    if title == 'Assumptions_Current':
        dest.column_dimensions['D'].width = 84
    dest.freeze_panes = 'B3'
    dest.auto_filter.ref = f'A2:{"C" if title == "Design_Decisions" else "D"}{dest.max_row}'
    expected = 32 if title == 'Design_Decisions' else 23
    assert dest.max_row - 2 == expected, (title, dest.max_row - 2)

# Opening the file in Excel will refresh cross-sheet formulas.
try:
    book.calculation.fullCalcOnLoad = True
    book.calculation.forceFullCalc = True
    book.calculation.calcMode = 'auto'
except AttributeError:
    pass
book.save(PATH)
print(f'Updated {PATH}; {len(book.sheetnames)} tabs, 7 resolved W5 questions, 32 D decisions, 23 A assumptions, submission alignment.')

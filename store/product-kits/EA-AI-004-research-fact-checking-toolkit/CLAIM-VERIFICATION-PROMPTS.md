# Claim Verification Prompt Set

## Atomic claim extraction
Split the supplied text into one factual proposition per row. Preserve qualifiers, units, dates and population. Do not silently strengthen a claim.

## Evidence matching
For each claim, identify the exact source passage or table cell supplied. Return: claim ID, verdict (supported / partial / contradicted / unverified), locator, reasoning, confidence and missing evidence. Never invent a source or locator.

## Contradiction analysis
Compare conflicting sources by publication date, underlying event date, methodology, definitions, geography, sample and incentives. Present both positions and explain what would resolve the conflict.

## Quantitative validation
Recalculate supplied totals, rates and percentage changes from raw values. Show formula, denominator, units and rounding. If data is missing, stop and state the gap.

## Executive synthesis
Write a concise answer with established facts, uncertainty, counterevidence, implications and limitations. Separate source-backed facts from analysis and recommendations.

## Citation audit
Check each material factual sentence for a nearby source. Confirm title, publisher, author if available, date, URL and exact locator. Flag broken or indirect citations; do not fabricate missing metadata.

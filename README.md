# Idem


## Roadmap

* validate with pyxform
* Validate sheet names (warn about extra)
* Validate column names (warn about extra, except choice filter)

### Formalize edits
#### Rows
* Added
* Removed
* Moved (can be considered a Remove + Add)
#### Columns
As long as they are valid xlsform:
* Added
* Removed (unless required)
* Moved (should it count as a change ?)
#### Cells
If the row AND the column are not affected by a relevant change:
* Filled
* Emptied
* Modified

## Process

Diffing is Hierarchical:

1. Ensure both input forms are valid
1. We perform a schema diff: for each of the sheets, we report on different columns. We can consider warnings on order differences.
1. We perform a row identity match: we perform an exact matching on the row identifying column: name for survey, name and list name for choices.
1. We perform fuzzy matching for the rest of the rows
1. Once operating on matched rows, we report on cell differences. for this we can deploy the myers diff algorithm.

## Potential work

1. Use Least Common Sequence algorithm to identify changes in question order. This presents several challenges since it operates on rows as atomic entities, while an xlsform follows groups that can be nested.

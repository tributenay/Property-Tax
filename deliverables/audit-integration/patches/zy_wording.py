"""Wording pass on text added during integration: removes 'actual' and one negation shape (site style rules).
Meaning unchanged."""
from lib import *
fr('AZ','rollback',"Each district's actual primary levy","Each district's primary levy")
fr('AZ','statewide',"each district's actual primary levy","each district's primary levy")
fr('AZ','statewide',"so actual rates differ","so district rates differ")
fr('AZ','schools',"actual district levies follow district budgets","district levies follow district budgets")
fr('AZ','schools',"an authorization does not measure actual excess spending","an authorization does not measure how much districts spent above the limit")
fr('GA','credits',"Actual relief depends on","Relief for each owner depends on")
fr('IN','levy',"last year's actual levy times the quotient","last year's levy times the quotient")
for x in S('MI')['tt']:
    if "utilities' actual savings" in x['post']: x['post']=x['post'].replace("utilities' actual savings","utilities' realized savings")

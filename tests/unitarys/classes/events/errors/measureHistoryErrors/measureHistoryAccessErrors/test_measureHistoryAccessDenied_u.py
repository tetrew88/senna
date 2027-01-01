"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryAccessErrors.measureHistoryAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryAccessDenied
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "measureHistoryAccessError",
        "event": "measure history access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of measure history access denied error",
        "classDescription": "class contained all basic information/functinality of a measure history access denied error"
    }

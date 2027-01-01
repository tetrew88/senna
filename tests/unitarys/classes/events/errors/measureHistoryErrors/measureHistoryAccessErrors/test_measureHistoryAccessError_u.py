"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryAccessErrors.measureHistoryAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryAccessError
    target = MeasureHistoryTarget()
    mothers = (ClassAccessError, MeasureHistoryError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "measureHistoryAccessError",
        "event": "measure history access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of measure history access error",
        "classDescription": "class contained all basic information/functinality of all measure history access error of the core"
    }

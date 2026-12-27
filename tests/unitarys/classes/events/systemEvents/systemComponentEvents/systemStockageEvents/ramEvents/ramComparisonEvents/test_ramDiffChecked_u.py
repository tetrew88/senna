"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramComparisonEvents.ramDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_ramDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the RamDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = RamDiffChecked
    target = RamTarget()
    mothers = (SystemStockageDiffChecked, RamComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "ramComparisonEvent",
        "event": "ram diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram diff checked event",
        "classDescription": "class contained all basic information/functinality of a ram diff checked event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageComparisonEvents.systemStockageEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_systemStockageEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = SystemStockageEqualityChecked
    target = SystemStockageTarget()
    mothers = (SystemComponentEqualityChecked, FolderEqualityChecked, SystemStockageComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemStockageComparisonEvent",
        "event": "system stockage equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage equality checked event",
        "classDescription": "class contained all basic information/functinality of a system stockage equality checked event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageComparisonEvents.systemStockageDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_systemStockageDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = SystemStockageDiffChecked
    target = SystemStockageTarget()
    mothers = (SystemComponentDiffChecked, FolderDiffChecked, SystemStockageComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemStockageComparisonEvent",
        "event": "system stockage diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage diff checked event",
        "classDescription": "class contained all basic information/functinality of a system stockage diff checked event"
    }

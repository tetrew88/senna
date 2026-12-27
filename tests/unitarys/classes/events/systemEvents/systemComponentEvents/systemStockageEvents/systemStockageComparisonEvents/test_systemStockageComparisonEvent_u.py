"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageComparisonEvents.systemStockageComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_systemStockageComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = SystemStockageComparisonEvent
    target = SystemStockageTarget()
    mothers = (SystemComponentComparisonEvent, FolderComparisonEvent, SystemStockageEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemStockageComparisonEvent",
        "event": "system stockage comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage comparison event",
        "classDescription": "class contained all basic information/functinality of a system stockage comparison event"
    }

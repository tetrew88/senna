"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramComparisonEvents.ramComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_ramComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the RamComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = RamComparisonEvent
    target = RamTarget()
    mothers = (SystemStockageComparisonEvent, RamEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "ramComparisonEvent",
        "event": "ram comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram comparison event",
        "classDescription": "class contained all basic information/functinality of a ram comparison event"
    }

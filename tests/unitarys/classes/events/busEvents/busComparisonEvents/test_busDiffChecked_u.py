"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busComparisonEvents.busDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_busDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the BusDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = BusDiffChecked
    target = BusTarget()
    mothers = (BusComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "busComparisonEvent",
        "event": "bus diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus diff checked event",
        "classDescription": "class contained all basic information/functinality of a bus diff checked event"
    }

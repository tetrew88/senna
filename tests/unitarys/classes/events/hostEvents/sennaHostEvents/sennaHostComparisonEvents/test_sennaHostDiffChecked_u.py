"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostComparisonEvents.sennaHostDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_sennaHostDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the SennaHostDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = SennaHostDiffChecked
    target = SennaHostTarget()
    mothers = (HostDiffChecked, SennaHostComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "sennaHostComparisonEvent",
        "event": "senna host diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host diff checked event",
        "classDescription": "class contained all basic information/functinality of a senna host diff checked event"
    }

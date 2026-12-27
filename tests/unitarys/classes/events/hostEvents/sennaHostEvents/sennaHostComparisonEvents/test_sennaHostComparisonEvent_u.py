"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostComparisonEvents.sennaHostComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_sennaHostComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the SennaHostComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = SennaHostComparisonEvent
    target = SennaHostTarget()
    mothers = (HostComparisonEvent, SennaHostEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "sennaHostComparisonEvent",
        "event": "senna host comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host comparison event",
        "classDescription": "class contained all basic information/functinality of a senna host comparison event"
    }

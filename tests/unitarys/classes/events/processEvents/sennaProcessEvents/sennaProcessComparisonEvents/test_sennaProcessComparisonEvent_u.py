"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessComparisonEvents.sennaProcessComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_sennaProcessComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = SennaProcessComparisonEvent
    target = SennaProcessTarget()
    mothers = (ProcessComparisonEvent, SennaProcessEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "sennaProcessComparisonEvent",
        "event": "senna process comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process comparison event",
        "classDescription": "class contained all basic information/functinality of a senna process comparison event"
    }

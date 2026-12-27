"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostComparisonEvents.externalHostComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_externalHostComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ExternalHostComparisonEvent
    target = ExternalHostTarget()
    mothers = (HostComparisonEvent, ExternalHostEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "externalHostComparisonEvent",
        "event": "external host comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host comparison event",
        "classDescription": "class contained all basic information/functinality of an external host comparison event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventComparisonEvents.eventComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_eventComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the EventComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = EventComparisonEvent
    target = EventTarget()
    mothers = (ClassComparisonEvent, EventEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "eventComparisonEvent",
        "event": "event comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event comparison event",
        "classDescription": "class contained all basic information/functinality of an event comparison event"
    }

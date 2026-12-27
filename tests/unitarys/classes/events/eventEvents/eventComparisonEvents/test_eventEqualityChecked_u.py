"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventComparisonEvents.eventEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_eventEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the EventEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = EventEqualityChecked
    target = EventTarget()
    mothers = (EventComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "eventComparisonEvent",
        "event": "event equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event equality checked event",
        "classDescription": "class contained all basic information/functinality of an event equality checked event"
    }

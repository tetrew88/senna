"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventComparisonEvents.eventDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_eventDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the EventDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = EventDiffChecked
    target = EventTarget()
    mothers = (EventComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "eventComparisonEvent",
        "event": "event diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event diff checked event",
        "classDescription": "class contained all basic information/functinality of an event diff checked event"
    }

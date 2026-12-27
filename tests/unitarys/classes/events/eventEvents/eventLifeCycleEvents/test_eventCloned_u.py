"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventCloned import *
from tests.commons.commonOperationTests_u import *

class Test_eventCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the EventCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = EventCloned
    target = EventTarget()
    mothers = (EventLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "eventLifeCycleEvent",
        "event": "event cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event cloned event",
        "classDescription": "class contained all basic information/functinality of an event cloned event"
    }

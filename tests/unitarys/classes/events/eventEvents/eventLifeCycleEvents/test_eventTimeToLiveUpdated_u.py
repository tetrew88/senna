"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventTimeToLiveUpdated
    target = EventTarget()
    mothers = (EventLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "eventLifeCycleEvent",
        "event": "event time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event time to live updated event",
        "classDescription": "class contained all basic information/functinality of an event time to live updated event"
    }

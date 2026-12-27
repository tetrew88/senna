"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventTimeToLiveResetted
    target = EventTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (EventTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "eventLifeCycleEvent",
        "event": "event time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event time to live resetted event",
        "classDescription": "class contained all basic information/functinality of an event time to live resetted event"
    }

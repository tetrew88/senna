"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStorageEvents.eventStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventStorageEvent
    target = EventTarget()
    mothers = (ClassStorageEvent, EventEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "eventStorageEvent",
        "event": "event storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event storage event",
        "classDescription": "class contained all basic information/functinality of an event storage event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStorageEvents.eventSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventSaved
    target = EventTarget()
    mothers = (EventStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "eventStorageEvent",
        "event": "event saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event saved event",
        "classDescription": "class contained all basic information/functinality of an event saved event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStorageEvents.eventUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventUnregistered
    target = EventTarget()
    mothers = (EventStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "eventStorageEvent",
        "event": "event unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event unregistered event",
        "classDescription": "class contained all basic information/functinality of an event unregistered event"
    }

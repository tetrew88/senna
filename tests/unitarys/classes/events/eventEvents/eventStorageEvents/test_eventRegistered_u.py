"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStorageEvents.eventRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventRegistered
    target = EventTarget()
    mothers = (EventStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "eventStorageEvent",
        "event": "event registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event registered event",
        "classDescription": "class contained all basic information/functinality of an event registered event"
    }

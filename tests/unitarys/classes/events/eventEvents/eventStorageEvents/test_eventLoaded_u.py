"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStorageEvents.eventLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventLoaded
    target = EventTarget()
    mothers = (EventStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "eventStorageEvent",
        "event": "event loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event loaded event",
        "classDescription": "class contained all basic information/functinality of an event loaded event"
    }

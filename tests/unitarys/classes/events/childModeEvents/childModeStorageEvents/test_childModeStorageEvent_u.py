"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStorageEvents.childModeStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeStorageEvent
    target = ChildModeTarget()
    mothers = (ClassStorageEvent, ChildModeEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "childModeStorageEvent",
        "event": "child mode storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode storage event",
        "classDescription": "class contained all basic information/functinality of a child mode storage event"
    }

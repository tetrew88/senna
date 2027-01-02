"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStorageEvents.childModeSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeSaved
    target = ChildModeTarget()
    mothers = (ChildModeStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "childModeStorageEvent",
        "event": "child mode saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode saved event",
        "classDescription": "class contained all basic information/functinality of a child mode saved event"
    }

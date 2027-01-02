"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStorageEvents.childModeLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeLoaded
    target = ChildModeTarget()
    mothers = (ChildModeStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "childModeStorageEvent",
        "event": "child mode loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode loaded event",
        "classDescription": "class contained all basic information/functinality of a child mode loaded event"
    }

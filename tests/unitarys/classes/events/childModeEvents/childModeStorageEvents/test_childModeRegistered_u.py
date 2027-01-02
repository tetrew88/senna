"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStorageEvents.childModeRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeRegistered
    target = ChildModeTarget()
    mothers = (ChildModeStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "childModeStorageEvent",
        "event": "child mode registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode registered event",
        "classDescription": "class contained all basic information/functinality of a child mode registered event"
    }

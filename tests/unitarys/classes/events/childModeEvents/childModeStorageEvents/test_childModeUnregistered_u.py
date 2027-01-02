"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStorageEvents.childModeUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeUnregistered
    target = ChildModeTarget()
    mothers = (ChildModeStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "childModeStorageEvent",
        "event": "child mode unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode unregistered event",
        "classDescription": "class contained all basic information/functinality of a child mode unregistered event"
    }

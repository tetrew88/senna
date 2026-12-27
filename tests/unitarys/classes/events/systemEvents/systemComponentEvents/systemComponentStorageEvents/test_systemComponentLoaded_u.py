"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStorageEvents.systemComponentLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentLoaded
    target = SystemComponentTarget()
    mothers = (SystemComponentStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "systemComponentStorageEvent",
        "event": "system component loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component loaded event",
        "classDescription": "class contained all basic information/functinality of a system component loaded event"
    }

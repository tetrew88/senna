"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemLoaded
    target = SystemTarget()
    mothers = (SystemStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "systemStorageEvent",
        "event": "system loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system loaded event",
        "classDescription": "class contained all basic information/functinality of a system loaded event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemRegistered
    target = SystemTarget()
    mothers = (SystemStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "systemStorageEvent",
        "event": "system registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system registered event",
        "classDescription": "class contained all basic information/functinality of a system registered event"
    }

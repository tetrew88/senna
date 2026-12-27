"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStorageEvents.systemComponentRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentRegistered
    target = SystemComponentTarget()
    mothers = (SystemComponentStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "systemComponentStorageEvent",
        "event": "system component registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component registered event",
        "classDescription": "class contained all basic information/functinality of a system component registered event"
    }

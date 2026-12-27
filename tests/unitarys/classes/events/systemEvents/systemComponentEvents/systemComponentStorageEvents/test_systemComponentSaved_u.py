"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStorageEvents.systemComponentSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentSaved
    target = SystemComponentTarget()
    mothers = (SystemComponentStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "systemComponentStorageEvent",
        "event": "system component saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component saved event",
        "classDescription": "class contained all basic information/functinality of a system component saved event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStorageEvents.processStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessStorageEvent
    target = ProcessTarget()
    mothers = (ClassStorageEvent, ProcessEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "processStorageEvent",
        "event": "process storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process storage event",
        "classDescription": "class contained all basic information/functinality of a process storage event"
    }

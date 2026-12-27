"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStorageEvents.processLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_processLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessLoaded
    target = ProcessTarget()
    mothers = (ProcessStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "processStorageEvent",
        "event": "process loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process loaded event",
        "classDescription": "class contained all basic information/functinality of a process loaded event"
    }

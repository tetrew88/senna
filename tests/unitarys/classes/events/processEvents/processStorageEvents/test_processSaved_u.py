"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStorageEvents.processSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_processSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessSaved
    target = ProcessTarget()
    mothers = (ProcessStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "processStorageEvent",
        "event": "process saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process saved event",
        "classDescription": "class contained all basic information/functinality of a process saved event"
    }

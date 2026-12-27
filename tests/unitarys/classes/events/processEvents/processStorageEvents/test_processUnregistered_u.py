"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStorageEvents.processUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_processUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessUnregistered
    target = ProcessTarget()
    mothers = (ProcessStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "processStorageEvent",
        "event": "process unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process unregistered event",
        "classDescription": "class contained all basic information/functinality of a process unregistered event"
    }

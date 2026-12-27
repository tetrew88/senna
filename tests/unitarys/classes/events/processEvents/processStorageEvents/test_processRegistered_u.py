"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStorageEvents.processRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_processRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessRegistered
    target = ProcessTarget()
    mothers = (ProcessStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "processStorageEvent",
        "event": "process registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process registered event",
        "classDescription": "class contained all basic information/functinality of a process registered event"
    }

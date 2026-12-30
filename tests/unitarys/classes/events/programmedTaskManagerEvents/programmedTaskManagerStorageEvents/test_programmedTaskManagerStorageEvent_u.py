"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStorageEvents.programmedTaskManagerStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerStorageEvent
    target = ProgrammedTaskManagerTarget()
    mothers = (ClassStorageEvent, ProgrammedTaskManagerEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "programmedTaskManagerStorageEvent",
        "event": "programmed task manager storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager storage event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager storage event"
    }

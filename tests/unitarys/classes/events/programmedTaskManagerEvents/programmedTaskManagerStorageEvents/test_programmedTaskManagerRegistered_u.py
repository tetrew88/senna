"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStorageEvents.programmedTaskManagerRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerRegistered
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "programmedTaskManagerStorageEvent",
        "event": "programmed task manager registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager registered event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager registered event"
    }

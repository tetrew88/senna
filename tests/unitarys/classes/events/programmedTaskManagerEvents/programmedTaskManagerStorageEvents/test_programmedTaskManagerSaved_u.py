"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStorageEvents.programmedTaskManagerSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerSaved
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "programmedTaskManagerStorageEvent",
        "event": "programmed task manager saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager saved event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager saved event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStorageEvents.programmedTaskSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskSaved
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "programmedTaskStorageEvent",
        "event": "programmed task saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task saved event",
        "classDescription": "class contained all basic information/functinality of a programmed task saved event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStorageEvents.programmedTaskRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskRegistered
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "programmedTaskStorageEvent",
        "event": "programmed task registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task registered event",
        "classDescription": "class contained all basic information/functinality of a programmed task registered event"
    }

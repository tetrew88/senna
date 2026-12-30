"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStorageEvents.programmedTaskLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskLoaded
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "programmedTaskStorageEvent",
        "event": "programmed task loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task loaded event",
        "classDescription": "class contained all basic information/functinality of a programmed task loaded event"
    }

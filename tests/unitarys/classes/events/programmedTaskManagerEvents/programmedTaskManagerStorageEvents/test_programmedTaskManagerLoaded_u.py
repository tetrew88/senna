"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStorageEvents.programmedTaskManagerLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerLoaded
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "programmedTaskManagerStorageEvent",
        "event": "programmed task manager loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager loaded event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager loaded event"
    }

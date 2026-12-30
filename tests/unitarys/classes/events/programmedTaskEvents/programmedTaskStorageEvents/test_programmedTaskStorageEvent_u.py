"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStorageEvents.programmedTaskStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskStorageEvent
    target = ProgrammedTaskTarget()
    mothers = (ClassStorageEvent, ProgrammedTaskEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "programmedTaskStorageEvent",
        "event": "programmed task storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task storage event",
        "classDescription": "class contained all basic information/functinality of a programmed task storage event"
    }

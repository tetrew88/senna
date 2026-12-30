"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStorageEvents.programmedTaskManagerUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerUnregistered
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "programmedTaskManagerStorageEvent",
        "event": "programmed task manager unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager unregistered event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager unregistered event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStorageEvents.programmedTaskUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskUnregistered
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "programmedTaskStorageEvent",
        "event": "programmed task unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task unregistered event",
        "classDescription": "class contained all basic information/functinality of a programmed task unregistered event"
    }

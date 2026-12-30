"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskLate import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskLate_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskLate

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskLate
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskOperationEvent,)
    defaultValues = {
        "programmedTaskDelay": 0.0,
        "programmedTaskOperation": "watch",
        "eventType": "programmedTaskOperationEvent",
        "event": "programmed task late",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task late event",
        "classDescription": "class contained all basic information/functinality of a programmed task late event"
    }

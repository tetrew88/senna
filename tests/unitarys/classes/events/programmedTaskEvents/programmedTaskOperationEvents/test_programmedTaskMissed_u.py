"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskMissed import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMissed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMissed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMissed
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskOperationEvent,)
    defaultValues = {
        "programmedTaskMissedDatetimeIsoFormat": "",
        "programmedTaskOperation": "skip",
        "eventType": "programmedTaskOperationEvent",
        "event": "programmed task missed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task missed event",
        "classDescription": "class contained all basic information/functinality of a programmed task missed event"
    }

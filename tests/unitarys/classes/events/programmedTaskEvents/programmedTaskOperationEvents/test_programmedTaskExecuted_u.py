"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskExecuted import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskExecuted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskExecuted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskExecuted
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskOperationEvent,)
    defaultValues = {
        "programmedTaskDuration": 0.0,
        "programmedTaskOperation": "end",
        "eventType": "programmedTaskOperationEvent",
        "event": "programmed task executed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task executed event",
        "classDescription": "class contained all basic information/functinality of a programmed task executed event"
    }

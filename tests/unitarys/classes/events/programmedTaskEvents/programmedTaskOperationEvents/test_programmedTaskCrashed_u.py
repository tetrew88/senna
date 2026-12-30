"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskCrashed import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskCrashed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskCrashed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskCrashed
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskOperationEvent,)
    defaultValues = {
        "programmedTaskErrorName": "",
        "programmedTaskOperation": "end",
        "eventType": "programmedTaskOperationEvent",
        "event": "programmed task crashed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task crashed event",
        "classDescription": "class contained all basic information/functinality of a programmed task crashed event"
    }

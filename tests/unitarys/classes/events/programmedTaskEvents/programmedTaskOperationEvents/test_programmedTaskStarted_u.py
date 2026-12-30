"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskStarted
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskOperationEvent,)
    defaultValues = {
        "programmedTaskOperation": "start",
        "eventType": "programmedTaskOperationEvent",
        "event": "programmed task started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task started event",
        "classDescription": "class contained all basic information/functinality of a programmed task started event"
    }

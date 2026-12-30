"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerOperationEvents.programmedTaskManagerStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerStarted
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerOperationEvent,)
    defaultValues = {
        "programmedTaskManagerOperation": "start",
        "eventType": "programmedTaskManagerOperationEvent",
        "event": "programmed task manager started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager started event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager started event"
    }

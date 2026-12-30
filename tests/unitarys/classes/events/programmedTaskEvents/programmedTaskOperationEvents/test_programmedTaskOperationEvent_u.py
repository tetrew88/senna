"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskOperationEvent
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskEvent,)
    defaultValues = {
        "programmedTaskOperation": "",
        "eventType": "programmedTaskOperationEvent",
        "event": "programmed task operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task operation event",
        "classDescription": "class contained all basic information/functinality of all programmed task operation event of the core"
    }

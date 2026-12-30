"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerAccessEvents.programmedTaskManagerInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerInspected
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "programmedTaskManagerAccessEvent",
        "event": "programmed task manager inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager inspected event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager inspected event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskAccessEvents.programmedTaskInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskInspected
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "programmedTaskAccessEvent",
        "event": "programmed task inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task inspected event",
        "classDescription": "class contained all basic information/functinality of a programmed task inspected event"
    }

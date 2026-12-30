"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskExpired
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskLifeCycleEvent,)
    defaultValues = {
        "eventType": "programmedTaskLifeCycleEvent",
        "event": "programmed task expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task expired event",
        "classDescription": "class contained all basic information/functinality of a programmed task expired event"
    }

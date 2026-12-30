"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskCrashedRepeatedly import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskCrashedRepeatedly_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskCrashedRepeatedly

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskCrashedRepeatedly
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskOperationEvent,)
    defaultValues = {
        "programmedTaskCrashesCount": 0,
        "programmedTaskOperation": "watch",
        "eventType": "programmedTaskOperationEvent",
        "event": "programmed task crashed repeatedly",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task crashed repeatedly event",
        "classDescription": "class contained all basic information/functinality of a programmed task crashed repeatedly event"
    }

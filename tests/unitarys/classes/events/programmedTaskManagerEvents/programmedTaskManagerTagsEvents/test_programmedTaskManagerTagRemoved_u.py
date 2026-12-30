"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerTagsEvents.programmedTaskManagerTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerTagRemoved
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "programmedTaskManagerTagsEvent",
        "event": "programmed task manager tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager tag removed event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager tag removed event"
    }

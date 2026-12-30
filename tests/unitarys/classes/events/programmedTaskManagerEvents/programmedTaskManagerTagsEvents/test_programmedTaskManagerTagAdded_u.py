"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerTagsEvents.programmedTaskManagerTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerTagAdded
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "programmedTaskManagerTagsEvent",
        "event": "programmed task manager tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager tag added event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager tag added event"
    }

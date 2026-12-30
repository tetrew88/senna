"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerTagsEvents.programmedTaskManagerTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerTagsEvent
    target = ProgrammedTaskManagerTarget()
    mothers = (ClassTagsEvent, ProgrammedTaskManagerEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "programmedTaskManagerTagsEvent",
        "event": "programmed task manager tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager tags event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager tags event"
    }

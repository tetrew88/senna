"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskTagsEvents.programmedTaskTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskTagsEvent
    target = ProgrammedTaskTarget()
    mothers = (ClassTagsEvent, ProgrammedTaskEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "programmedTaskTagsEvent",
        "event": "programmed task tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task tags event",
        "classDescription": "class contained all basic information/functinality of a programmed task tags event"
    }

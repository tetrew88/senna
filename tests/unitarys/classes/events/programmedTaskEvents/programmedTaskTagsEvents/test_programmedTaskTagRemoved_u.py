"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskTagsEvents.programmedTaskTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskTagRemoved
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "programmedTaskTagsEvent",
        "event": "programmed task tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task tag removed event",
        "classDescription": "class contained all basic information/functinality of a programmed task tag removed event"
    }

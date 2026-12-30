"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskTagsEvents.programmedTaskTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskTagAdded
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "programmedTaskTagsEvent",
        "event": "programmed task tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task tag added event",
        "classDescription": "class contained all basic information/functinality of a programmed task tag added event"
    }

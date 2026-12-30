"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskTagsEvents.programmedTaskTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskTagsUpdated
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "programmedTaskTagsEvent",
        "event": "programmed task tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task tags updated event",
        "classDescription": "class contained all basic information/functinality of a programmed task tags updated event"
    }

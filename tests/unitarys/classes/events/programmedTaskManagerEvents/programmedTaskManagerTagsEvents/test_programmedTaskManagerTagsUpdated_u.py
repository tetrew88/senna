"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerTagsEvents.programmedTaskManagerTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerTagsUpdated
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "programmedTaskManagerTagsEvent",
        "event": "programmed task manager tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager tags updated event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager tags updated event"
    }

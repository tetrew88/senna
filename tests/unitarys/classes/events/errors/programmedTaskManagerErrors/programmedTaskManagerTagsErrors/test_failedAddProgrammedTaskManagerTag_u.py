"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerTagsErrors.failedAddProgrammedTaskManagerTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddProgrammedTaskManagerTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddProgrammedTaskManagerTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddProgrammedTaskManagerTag
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "programmedTaskManagerTagsError",
        "event": "failed add programmed task manager tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add programmed task manager tag error",
        "classDescription": "class contained all basic information/functinality of a failed add programmed task manager tag error"
    }

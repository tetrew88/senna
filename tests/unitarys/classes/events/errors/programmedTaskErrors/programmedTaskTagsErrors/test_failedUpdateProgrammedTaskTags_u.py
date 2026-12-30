"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskTagsErrors.failedUpdateProgrammedTaskTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProgrammedTaskTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProgrammedTaskTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProgrammedTaskTags
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "programmedTaskTagsError",
        "event": "failed update programmed task tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update programmed task tags error",
        "classDescription": "class contained all basic information/functinality of a failed update programmed task tags error"
    }

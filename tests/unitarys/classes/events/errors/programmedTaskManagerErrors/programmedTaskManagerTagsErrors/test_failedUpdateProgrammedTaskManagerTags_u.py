"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerTagsErrors.failedUpdateProgrammedTaskManagerTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProgrammedTaskManagerTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProgrammedTaskManagerTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProgrammedTaskManagerTags
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "programmedTaskManagerTagsError",
        "event": "failed update programmed task manager tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update programmed task manager tags error",
        "classDescription": "class contained all basic information/functinality of a failed update programmed task manager tags error"
    }

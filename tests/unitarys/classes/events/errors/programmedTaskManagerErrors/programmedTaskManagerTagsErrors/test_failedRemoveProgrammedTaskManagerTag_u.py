"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerTagsErrors.failedRemoveProgrammedTaskManagerTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveProgrammedTaskManagerTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveProgrammedTaskManagerTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveProgrammedTaskManagerTag
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "programmedTaskManagerTagsError",
        "event": "failed remove programmed task manager tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove programmed task manager tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove programmed task manager tag error"
    }

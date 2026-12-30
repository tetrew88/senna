"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskTagsErrors.failedAddProgrammedTaskTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddProgrammedTaskTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddProgrammedTaskTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddProgrammedTaskTag
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "programmedTaskTagsError",
        "event": "failed add programmed task tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add programmed task tag error",
        "classDescription": "class contained all basic information/functinality of a failed add programmed task tag error"
    }

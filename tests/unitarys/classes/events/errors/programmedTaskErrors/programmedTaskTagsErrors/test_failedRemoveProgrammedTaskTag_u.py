"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskTagsErrors.failedRemoveProgrammedTaskTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveProgrammedTaskTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveProgrammedTaskTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveProgrammedTaskTag
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "programmedTaskTagsError",
        "event": "failed remove programmed task tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove programmed task tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove programmed task tag error"
    }

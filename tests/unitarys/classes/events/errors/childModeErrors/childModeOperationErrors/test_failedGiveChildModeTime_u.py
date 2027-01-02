"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeOperationErrors.failedGiveChildModeTime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGiveChildModeTime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGiveChildModeTime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGiveChildModeTime
    target = ChildModeTarget()
    mothers = (ChildModeOperationError,)
    defaultValues = {
        "childModeAction": "giveTime",
        "eventType": "childModeOperationError",
        "event": "failed give child mode time",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed give child mode time error",
        "classDescription": "class contained all basic information/functinality of a failed give child mode time error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.failedResetFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetFileTimeToLive
    target = FileTarget()
    mothers = (FileLifeCycleError,)
    defaultValues = {
        "eventType": "fileLifeCycleError",
        "event": "failed reset file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset file time to live error"
    }

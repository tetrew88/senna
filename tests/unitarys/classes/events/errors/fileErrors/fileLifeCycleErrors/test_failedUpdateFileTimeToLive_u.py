"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.failedUpdateFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateFileTimeToLive
    target = FileTarget()
    mothers = (FileLifeCycleError,)
    defaultValues = {
        "eventType": "fileLifeCycleError",
        "event": "failed update file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update file time to live error"
    }

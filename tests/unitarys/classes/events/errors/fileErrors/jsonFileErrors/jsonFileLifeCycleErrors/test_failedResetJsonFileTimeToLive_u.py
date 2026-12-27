"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.failedResetJsonFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetJsonFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetJsonFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetJsonFileTimeToLive
    target = JsonFileTarget()
    mothers = (FailedResetFileTimeToLive, JsonFileLifeCycleError)
    defaultValues = {
        "eventType": "jsonFileLifeCycleError",
        "event": "failed reset json file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset json file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset json file time to live error"
    }

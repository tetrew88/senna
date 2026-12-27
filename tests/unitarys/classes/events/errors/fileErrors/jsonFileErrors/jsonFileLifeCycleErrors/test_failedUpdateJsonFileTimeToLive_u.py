"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.failedUpdateJsonFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonFileTimeToLive
    target = JsonFileTarget()
    mothers = (FailedUpdateFileTimeToLive, JsonFileLifeCycleError)
    defaultValues = {
        "eventType": "jsonFileLifeCycleError",
        "event": "failed update json file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update json file time to live error"
    }

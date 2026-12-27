"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.failedResetJsonConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetJsonConfigFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetJsonConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetJsonConfigFileTimeToLive
    target = JsonConfigFileTarget()
    mothers = (FailedResetJsonFileTimeToLive, FailedResetConfigFileTimeToLive, JsonConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "jsonConfigFileLifeCycleError",
        "event": "failed reset json config file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset json config file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset json config file time to live error"
    }

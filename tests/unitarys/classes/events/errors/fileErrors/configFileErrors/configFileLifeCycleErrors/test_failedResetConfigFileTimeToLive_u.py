"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.failedResetConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetConfigFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetConfigFileTimeToLive
    target = ConfigFileTarget()
    mothers = (FailedResetFileTimeToLive, ConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "configFileLifeCycleError",
        "event": "failed reset config file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset config file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset config file time to live error"
    }

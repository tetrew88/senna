"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.failedUpdateConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateConfigFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateConfigFileTimeToLive
    target = ConfigFileTarget()
    mothers = (FailedUpdateFileTimeToLive, ConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "configFileLifeCycleError",
        "event": "failed update config file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update config file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update config file time to live error"
    }

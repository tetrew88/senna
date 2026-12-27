"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.failedUpdateConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateConfigFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateConfigFileTimeToLive
    target = ConfigFileTarget()

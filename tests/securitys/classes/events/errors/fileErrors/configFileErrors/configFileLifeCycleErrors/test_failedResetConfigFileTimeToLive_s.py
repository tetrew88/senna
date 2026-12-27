"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.failedResetConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetConfigFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetConfigFileTimeToLive
    target = ConfigFileTarget()

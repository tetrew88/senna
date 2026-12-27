"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.failedResetConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetConfigFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetConfigFileTimeToLive
    target = ConfigFileTarget()

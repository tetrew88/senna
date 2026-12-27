"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.failedUpdateConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateConfigFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateConfigFileTimeToLive
    target = ConfigFileTarget()

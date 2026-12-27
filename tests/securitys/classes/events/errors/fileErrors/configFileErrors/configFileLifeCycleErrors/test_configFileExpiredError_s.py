"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.configFileExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileExpiredError
    target = ConfigFileTarget()

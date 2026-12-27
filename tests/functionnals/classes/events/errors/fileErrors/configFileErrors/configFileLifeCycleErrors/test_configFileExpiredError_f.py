"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.configFileExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileExpiredError
    target = ConfigFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.configFileLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileLifeCycleError
    target = ConfigFileTarget()

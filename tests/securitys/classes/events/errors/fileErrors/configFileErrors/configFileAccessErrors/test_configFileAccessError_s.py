"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileAccessError
    target = ConfigFileTarget()

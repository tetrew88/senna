"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFileUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileUnlockedError
    target = ConfigFileTarget()

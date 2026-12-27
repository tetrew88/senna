"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFileUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileUnlockedError
    target = ConfigFileTarget()

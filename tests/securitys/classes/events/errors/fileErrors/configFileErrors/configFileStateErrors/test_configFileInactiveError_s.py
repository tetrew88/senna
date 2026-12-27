"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFileInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileInactiveError
    target = ConfigFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileError import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileError
    target = ConfigFileTarget()

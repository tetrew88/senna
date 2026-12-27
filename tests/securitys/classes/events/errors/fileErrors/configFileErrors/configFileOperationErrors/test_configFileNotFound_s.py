"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileNotFound
    target = ConfigFileTarget()

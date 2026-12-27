"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.unsupportedConfigFileFormat import *
from tests.commons.commonTargetEventTests_s import *

class Test_unsupportedConfigFileFormat_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UnsupportedConfigFileFormat

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UnsupportedConfigFileFormat
    target = ConfigFileTarget()

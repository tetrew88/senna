"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.invalidConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidConfigFile
    target = ConfigFileTarget()

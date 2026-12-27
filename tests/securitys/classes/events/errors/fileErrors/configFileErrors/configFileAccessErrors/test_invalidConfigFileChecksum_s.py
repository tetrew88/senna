"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.invalidConfigFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidConfigFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidConfigFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidConfigFileChecksum
    target = ConfigFileTarget()

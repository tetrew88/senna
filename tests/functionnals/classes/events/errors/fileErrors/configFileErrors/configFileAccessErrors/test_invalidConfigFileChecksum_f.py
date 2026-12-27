"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.invalidConfigFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidConfigFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidConfigFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidConfigFileChecksum
    target = ConfigFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.failedCheckConfigFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckConfigFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckConfigFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckConfigFileChecksum
    target = ConfigFileTarget()

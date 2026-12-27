"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.failedCheckJsonConfigFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonConfigFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonConfigFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonConfigFileChecksum
    target = JsonConfigFileTarget()

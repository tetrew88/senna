"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.failedCheckJsonConfigFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckJsonConfigFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckJsonConfigFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckJsonConfigFileChecksum
    target = JsonConfigFileTarget()

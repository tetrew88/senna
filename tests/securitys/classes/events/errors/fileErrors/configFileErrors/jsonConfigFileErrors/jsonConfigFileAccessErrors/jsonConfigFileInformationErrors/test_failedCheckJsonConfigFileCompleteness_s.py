"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedCheckJsonConfigFileCompleteness import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonConfigFileCompleteness_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonConfigFileCompleteness

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonConfigFileCompleteness
    target = JsonConfigFileTarget()

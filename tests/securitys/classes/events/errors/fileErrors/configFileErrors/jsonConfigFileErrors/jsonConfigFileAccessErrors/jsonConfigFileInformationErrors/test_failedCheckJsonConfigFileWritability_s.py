"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedCheckJsonConfigFileWritability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonConfigFileWritability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonConfigFileWritability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonConfigFileWritability
    target = JsonConfigFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedCheckJsonConfigFileReadability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonConfigFileReadability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonConfigFileReadability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonConfigFileReadability
    target = JsonConfigFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedCheckJsonConfigFileExecutability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonConfigFileExecutability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonConfigFileExecutability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonConfigFileExecutability
    target = JsonConfigFileTarget()

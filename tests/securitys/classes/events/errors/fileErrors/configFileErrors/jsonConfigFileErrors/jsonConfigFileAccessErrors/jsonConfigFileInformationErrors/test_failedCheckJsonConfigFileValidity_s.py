"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedCheckJsonConfigFileValidity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonConfigFileValidity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonConfigFileValidity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonConfigFileValidity
    target = JsonConfigFileTarget()

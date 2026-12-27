"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedCheckJsonConfigFileExistence import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonConfigFileExistence_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonConfigFileExistence

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonConfigFileExistence
    target = JsonConfigFileTarget()

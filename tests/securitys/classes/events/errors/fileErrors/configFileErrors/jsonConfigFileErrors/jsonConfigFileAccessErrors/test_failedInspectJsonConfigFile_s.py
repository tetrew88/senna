"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.failedInspectJsonConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectJsonConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectJsonConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectJsonConfigFile
    target = JsonConfigFileTarget()

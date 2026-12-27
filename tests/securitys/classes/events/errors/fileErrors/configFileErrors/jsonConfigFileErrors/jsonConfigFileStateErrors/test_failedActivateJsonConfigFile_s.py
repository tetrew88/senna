"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedActivateJsonConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateJsonConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateJsonConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateJsonConfigFile
    target = JsonConfigFileTarget()

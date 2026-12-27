"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedDisableJsonConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableJsonConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableJsonConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableJsonConfigFile
    target = JsonConfigFileTarget()

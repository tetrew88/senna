"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.failedReadJsonConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedReadJsonConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedReadJsonConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedReadJsonConfigFile
    target = JsonConfigFileTarget()

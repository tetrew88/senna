"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.failedReadConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedReadConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedReadConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedReadConfigFile
    target = ConfigFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.failedInspectConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectConfigFile
    target = ConfigFileTarget()

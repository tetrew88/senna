"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.failedInspectJsonConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectJsonConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectJsonConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectJsonConfigFile
    target = JsonConfigFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedActivateJsonConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateJsonConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateJsonConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateJsonConfigFile
    target = JsonConfigFileTarget()

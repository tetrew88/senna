"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedDisableJsonConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableJsonConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableJsonConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableJsonConfigFile
    target = JsonConfigFileTarget()

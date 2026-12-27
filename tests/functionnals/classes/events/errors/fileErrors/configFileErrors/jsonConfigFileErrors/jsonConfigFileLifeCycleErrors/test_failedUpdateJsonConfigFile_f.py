"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.failedUpdateJsonConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateJsonConfigFile
    target = JsonConfigFileTarget()

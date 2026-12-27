"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.failedInitializeJsonConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeJsonConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeJsonConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeJsonConfigFile
    target = JsonConfigFileTarget()

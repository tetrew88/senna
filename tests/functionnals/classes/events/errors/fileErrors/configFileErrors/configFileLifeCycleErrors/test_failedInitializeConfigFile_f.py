"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.failedInitializeConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeConfigFile
    target = ConfigFileTarget()

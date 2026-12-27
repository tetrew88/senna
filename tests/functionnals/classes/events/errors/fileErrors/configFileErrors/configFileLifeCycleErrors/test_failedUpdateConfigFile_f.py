"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.failedUpdateConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateConfigFile
    target = ConfigFileTarget()

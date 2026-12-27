"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.failedCreateConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateConfigFile
    target = ConfigFileTarget()

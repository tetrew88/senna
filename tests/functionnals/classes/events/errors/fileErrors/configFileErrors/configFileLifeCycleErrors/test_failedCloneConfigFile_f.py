"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.failedCloneConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneConfigFile
    target = ConfigFileTarget()

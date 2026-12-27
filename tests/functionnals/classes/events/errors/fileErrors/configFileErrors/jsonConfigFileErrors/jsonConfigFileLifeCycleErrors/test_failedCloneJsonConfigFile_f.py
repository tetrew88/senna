"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.failedCloneJsonConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneJsonConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneJsonConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneJsonConfigFile
    target = JsonConfigFileTarget()

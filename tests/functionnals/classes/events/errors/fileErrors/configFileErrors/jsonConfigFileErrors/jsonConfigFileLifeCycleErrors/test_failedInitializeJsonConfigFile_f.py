"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.failedInitializeJsonConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeJsonConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeJsonConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeJsonConfigFile
    target = JsonConfigFileTarget()

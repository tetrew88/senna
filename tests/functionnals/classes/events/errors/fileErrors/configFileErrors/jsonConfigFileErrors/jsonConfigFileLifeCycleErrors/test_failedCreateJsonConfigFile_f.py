"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.failedCreateJsonConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateJsonConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateJsonConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateJsonConfigFile
    target = JsonConfigFileTarget()

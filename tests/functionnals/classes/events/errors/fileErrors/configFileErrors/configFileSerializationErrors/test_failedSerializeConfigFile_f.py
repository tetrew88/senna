"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileSerializationErrors.failedSerializeConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeConfigFile
    target = ConfigFileTarget()

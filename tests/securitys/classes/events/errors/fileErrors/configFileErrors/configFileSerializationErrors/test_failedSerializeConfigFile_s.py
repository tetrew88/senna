"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileSerializationErrors.failedSerializeConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeConfigFile
    target = ConfigFileTarget()

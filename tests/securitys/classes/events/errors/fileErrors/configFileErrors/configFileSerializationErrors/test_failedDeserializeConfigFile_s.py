"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileSerializationErrors.failedDeserializeConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeConfigFile
    target = ConfigFileTarget()

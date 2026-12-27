"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileSerializationErrors.failedDeserializeJsonConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeJsonConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeJsonConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeJsonConfigFile
    target = JsonConfigFileTarget()

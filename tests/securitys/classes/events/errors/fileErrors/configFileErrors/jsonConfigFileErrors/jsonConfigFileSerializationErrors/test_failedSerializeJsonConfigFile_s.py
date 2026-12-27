"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileSerializationErrors.failedSerializeJsonConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeJsonConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeJsonConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeJsonConfigFile
    target = JsonConfigFileTarget()

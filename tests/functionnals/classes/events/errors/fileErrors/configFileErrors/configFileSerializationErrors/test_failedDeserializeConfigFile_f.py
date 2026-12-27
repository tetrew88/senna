"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileSerializationErrors.failedDeserializeConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeConfigFile
    target = ConfigFileTarget()

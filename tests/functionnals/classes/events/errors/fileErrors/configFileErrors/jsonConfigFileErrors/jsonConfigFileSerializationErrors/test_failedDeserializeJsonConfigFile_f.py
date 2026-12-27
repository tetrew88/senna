"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileSerializationErrors.failedDeserializeJsonConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeJsonConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeJsonConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeJsonConfigFile
    target = JsonConfigFileTarget()

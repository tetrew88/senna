"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileSerializationErrors.failedSerializeJsonConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeJsonConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeJsonConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeJsonConfigFile
    target = JsonConfigFileTarget()

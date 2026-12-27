"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.failedUpdateJsonConfigFileExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonConfigFileExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonConfigFileExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonConfigFileExtraData
    target = JsonConfigFileTarget()

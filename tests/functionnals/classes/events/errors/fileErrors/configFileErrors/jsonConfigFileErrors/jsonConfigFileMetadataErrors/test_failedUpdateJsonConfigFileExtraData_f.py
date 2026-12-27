"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.failedUpdateJsonConfigFileExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonConfigFileExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonConfigFileExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateJsonConfigFileExtraData
    target = JsonConfigFileTarget()

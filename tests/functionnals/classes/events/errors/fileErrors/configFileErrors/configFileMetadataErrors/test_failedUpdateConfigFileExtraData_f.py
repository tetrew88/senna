"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.failedUpdateConfigFileExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateConfigFileExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateConfigFileExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateConfigFileExtraData
    target = ConfigFileTarget()

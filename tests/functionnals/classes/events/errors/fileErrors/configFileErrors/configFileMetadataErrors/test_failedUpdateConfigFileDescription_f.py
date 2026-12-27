"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.failedUpdateConfigFileDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateConfigFileDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateConfigFileDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateConfigFileDescription
    target = ConfigFileTarget()

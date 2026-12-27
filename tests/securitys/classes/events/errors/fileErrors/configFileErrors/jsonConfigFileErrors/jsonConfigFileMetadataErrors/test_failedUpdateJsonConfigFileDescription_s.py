"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.failedUpdateJsonConfigFileDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonConfigFileDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonConfigFileDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonConfigFileDescription
    target = JsonConfigFileTarget()

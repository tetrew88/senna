"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.failedUpdateJsonConfigFileDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonConfigFileDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonConfigFileDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateJsonConfigFileDescription
    target = JsonConfigFileTarget()

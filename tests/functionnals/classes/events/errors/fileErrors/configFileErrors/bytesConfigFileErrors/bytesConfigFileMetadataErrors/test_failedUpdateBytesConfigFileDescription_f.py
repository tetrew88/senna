"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.failedUpdateBytesConfigFileDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesConfigFileDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesConfigFileDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBytesConfigFileDescription
    target = BytesConfigFileTarget()

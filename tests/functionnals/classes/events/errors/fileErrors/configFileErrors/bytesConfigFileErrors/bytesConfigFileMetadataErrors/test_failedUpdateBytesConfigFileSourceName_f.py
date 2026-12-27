"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.failedUpdateBytesConfigFileSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesConfigFileSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesConfigFileSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBytesConfigFileSourceName
    target = BytesConfigFileTarget()

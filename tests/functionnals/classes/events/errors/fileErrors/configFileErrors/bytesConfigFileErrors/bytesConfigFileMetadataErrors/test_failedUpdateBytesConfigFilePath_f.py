"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.failedUpdateBytesConfigFilePath import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesConfigFilePath_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesConfigFilePath

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBytesConfigFilePath
    target = BytesConfigFileTarget()

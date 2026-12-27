"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.failedUpdateBytesConfigFileIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesConfigFileIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesConfigFileIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesConfigFileIdentity
    target = BytesConfigFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileTagsErrors.failedAddBytesConfigFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddBytesConfigFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddBytesConfigFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddBytesConfigFileTag
    target = BytesConfigFileTarget()

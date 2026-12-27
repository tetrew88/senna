"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileTagsErrors.failedRemoveBytesConfigFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveBytesConfigFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveBytesConfigFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveBytesConfigFileTag
    target = BytesConfigFileTarget()

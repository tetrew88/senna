"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileTagsErrors.failedRemoveBytesConfigFileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveBytesConfigFileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveBytesConfigFileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveBytesConfigFileTag
    target = BytesConfigFileTarget()

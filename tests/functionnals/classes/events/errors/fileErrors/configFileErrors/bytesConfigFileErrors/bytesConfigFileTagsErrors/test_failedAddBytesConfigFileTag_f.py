"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileTagsErrors.failedAddBytesConfigFileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddBytesConfigFileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddBytesConfigFileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddBytesConfigFileTag
    target = BytesConfigFileTarget()

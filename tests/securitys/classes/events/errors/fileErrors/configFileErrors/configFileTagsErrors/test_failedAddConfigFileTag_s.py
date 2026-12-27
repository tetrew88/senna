"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileTagsErrors.failedAddConfigFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddConfigFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddConfigFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddConfigFileTag
    target = ConfigFileTarget()

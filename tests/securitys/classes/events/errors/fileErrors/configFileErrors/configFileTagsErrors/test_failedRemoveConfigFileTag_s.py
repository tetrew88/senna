"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileTagsErrors.failedRemoveConfigFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveConfigFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveConfigFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveConfigFileTag
    target = ConfigFileTarget()

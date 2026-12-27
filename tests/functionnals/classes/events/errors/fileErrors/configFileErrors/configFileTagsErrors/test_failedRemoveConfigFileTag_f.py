"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileTagsErrors.failedRemoveConfigFileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveConfigFileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveConfigFileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveConfigFileTag
    target = ConfigFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileTagsErrors.failedAddConfigFileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddConfigFileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddConfigFileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddConfigFileTag
    target = ConfigFileTarget()

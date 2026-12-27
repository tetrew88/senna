"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileTagsErrors.failedRemoveLogFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveLogFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveLogFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveLogFileTag
    target = LogFileTarget()

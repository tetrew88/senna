"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileTagsErrors.failedAddLogFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddLogFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddLogFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddLogFileTag
    target = LogFileTarget()

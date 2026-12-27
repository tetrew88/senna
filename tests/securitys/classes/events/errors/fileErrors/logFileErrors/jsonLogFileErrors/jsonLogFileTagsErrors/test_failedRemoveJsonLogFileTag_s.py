"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileTagsErrors.failedRemoveJsonLogFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveJsonLogFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveJsonLogFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveJsonLogFileTag
    target = JsonLogFileTarget()

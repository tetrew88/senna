"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileTagsErrors.failedAddJsonLogFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddJsonLogFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddJsonLogFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddJsonLogFileTag
    target = JsonLogFileTarget()

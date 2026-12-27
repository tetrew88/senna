"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.failedCheckJsonLogFileConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonLogFileConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonLogFileConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonLogFileConformity
    target = JsonLogFileTarget()

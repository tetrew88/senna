"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedCheckLogFileConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckLogFileConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckLogFileConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckLogFileConformity
    target = LogFileTarget()

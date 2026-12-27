"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedCheckLogFileConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckLogFileConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckLogFileConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckLogFileConformity
    target = LogFileTarget()

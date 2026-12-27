"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.failedCheckJsonLogFileConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckJsonLogFileConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckJsonLogFileConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckJsonLogFileConformity
    target = JsonLogFileTarget()

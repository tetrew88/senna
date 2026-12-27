"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileTagsErrors.failedRemoveLogFileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveLogFileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveLogFileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveLogFileTag
    target = LogFileTarget()

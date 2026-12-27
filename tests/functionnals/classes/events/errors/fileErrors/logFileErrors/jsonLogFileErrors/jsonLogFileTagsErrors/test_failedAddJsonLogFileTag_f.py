"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileTagsErrors.failedAddJsonLogFileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddJsonLogFileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddJsonLogFileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddJsonLogFileTag
    target = JsonLogFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileTagsErrors.logFileTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileTagsError
    target = LogFileTarget()

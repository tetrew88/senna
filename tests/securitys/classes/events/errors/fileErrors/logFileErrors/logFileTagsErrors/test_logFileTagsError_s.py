"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileTagsErrors.logFileTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileTagsError
    target = LogFileTarget()

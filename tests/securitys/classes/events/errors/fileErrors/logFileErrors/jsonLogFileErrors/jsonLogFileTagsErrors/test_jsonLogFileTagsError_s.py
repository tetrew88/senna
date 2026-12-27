"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileTagsErrors.jsonLogFileTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileTagsError
    target = JsonLogFileTarget()

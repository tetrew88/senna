"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileTagsErrors.jsonLogFileTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileTagsError
    target = JsonLogFileTarget()

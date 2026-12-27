"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileAttributeNotConform
    target = JsonLogFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileNotConform
    target = JsonLogFileTarget()

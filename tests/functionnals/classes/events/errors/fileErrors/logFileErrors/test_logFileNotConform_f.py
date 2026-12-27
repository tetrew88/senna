"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileNotConform
    target = LogFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileAttributeNotConform
    target = LogFileTarget()

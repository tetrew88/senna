"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileAttributeNotConform
    target = LogFileTarget()

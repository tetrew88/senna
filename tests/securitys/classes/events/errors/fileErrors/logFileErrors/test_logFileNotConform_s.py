"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileNotConform
    target = LogFileTarget()

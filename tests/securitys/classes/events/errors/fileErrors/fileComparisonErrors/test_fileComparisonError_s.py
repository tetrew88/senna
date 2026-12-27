"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileComparisonErrors.fileComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileComparisonError
    target = FileTarget()

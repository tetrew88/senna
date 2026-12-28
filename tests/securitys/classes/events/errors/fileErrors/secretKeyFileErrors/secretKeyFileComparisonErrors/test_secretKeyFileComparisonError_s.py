"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileComparisonErrors.secretKeyFileComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileComparisonError
    target = SecretKeyFileTarget()

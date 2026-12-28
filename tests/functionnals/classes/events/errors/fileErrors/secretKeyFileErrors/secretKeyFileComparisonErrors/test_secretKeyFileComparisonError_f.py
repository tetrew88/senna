"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileComparisonErrors.secretKeyFileComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileComparisonError
    target = SecretKeyFileTarget()

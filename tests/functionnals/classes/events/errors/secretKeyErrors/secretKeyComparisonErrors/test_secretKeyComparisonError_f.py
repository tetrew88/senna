"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyComparisonErrors.secretKeyComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyComparisonError
    target = SecretKeyTarget()

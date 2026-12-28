"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyComparisonEvents.secretKeyEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyEqualityChecked
    target = SecretKeyTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyComparisonEvents.secretKeyEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyEqualityChecked
    target = SecretKeyTarget()

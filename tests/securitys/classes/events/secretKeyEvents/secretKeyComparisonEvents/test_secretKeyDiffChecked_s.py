"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyComparisonEvents.secretKeyDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyDiffChecked
    target = SecretKeyTarget()

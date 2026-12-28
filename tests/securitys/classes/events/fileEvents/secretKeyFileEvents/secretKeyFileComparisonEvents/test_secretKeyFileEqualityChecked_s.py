"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileComparisonEvents.secretKeyFileEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileEqualityChecked
    target = SecretKeyFileTarget()

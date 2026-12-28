"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyComparisonEvents.secretKeyComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyComparisonEvent
    target = SecretKeyTarget()

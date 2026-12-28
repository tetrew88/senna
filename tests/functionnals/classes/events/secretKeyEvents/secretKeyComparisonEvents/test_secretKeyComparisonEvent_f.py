"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyComparisonEvents.secretKeyComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyComparisonEvent
    target = SecretKeyTarget()

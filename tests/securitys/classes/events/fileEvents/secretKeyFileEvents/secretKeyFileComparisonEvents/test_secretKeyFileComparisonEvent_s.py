"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileComparisonEvents.secretKeyFileComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileComparisonEvent
    target = SecretKeyFileTarget()

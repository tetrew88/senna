"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileComparisonEvents.secretKeyFileComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileComparisonEvent
    target = SecretKeyFileTarget()

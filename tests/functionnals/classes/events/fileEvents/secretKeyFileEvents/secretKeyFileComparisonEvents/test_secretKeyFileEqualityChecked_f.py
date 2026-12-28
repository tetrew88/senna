"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileComparisonEvents.secretKeyFileEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileEqualityChecked
    target = SecretKeyFileTarget()

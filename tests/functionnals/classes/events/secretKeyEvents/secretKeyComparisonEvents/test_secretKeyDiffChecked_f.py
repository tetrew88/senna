"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyComparisonEvents.secretKeyDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyDiffChecked
    target = SecretKeyTarget()

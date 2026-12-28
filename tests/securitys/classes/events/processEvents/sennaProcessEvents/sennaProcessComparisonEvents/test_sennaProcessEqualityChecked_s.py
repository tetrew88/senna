"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessComparisonEvents.sennaProcessEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessEqualityChecked
    target = SennaProcessTarget()

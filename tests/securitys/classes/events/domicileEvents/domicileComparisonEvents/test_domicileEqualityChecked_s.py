"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileComparisonEvents.domicileEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileEqualityChecked
    target = DomicileTarget()
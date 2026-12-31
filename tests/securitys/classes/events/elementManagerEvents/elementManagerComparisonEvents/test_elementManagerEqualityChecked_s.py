"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerComparisonEvents.elementManagerEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerEqualityChecked
    target = ElementManagerTarget()
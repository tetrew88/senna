"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerComparisonEvents.elementManagerEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerEqualityChecked
    target = ElementManagerTarget()
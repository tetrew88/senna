"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileComparisonEvents.domicileEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileEqualityChecked
    target = DomicileTarget()
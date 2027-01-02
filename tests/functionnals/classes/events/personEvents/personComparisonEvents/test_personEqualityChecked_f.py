"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personComparisonEvents.personEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_personEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonEqualityChecked
    target = PersonTarget()

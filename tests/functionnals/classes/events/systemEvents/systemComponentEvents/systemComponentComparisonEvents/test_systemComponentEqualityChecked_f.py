"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentComparisonEvents.systemComponentEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentEqualityChecked
    target = SystemComponentTarget()

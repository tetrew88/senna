"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessComparisonEvents.personAccessDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessDiffChecked
    target = PersonAccessTarget()

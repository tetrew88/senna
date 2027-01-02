"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessComparisonEvents.personAccessDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessDiffChecked
    target = PersonAccessTarget()

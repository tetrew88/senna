"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personComparisonEvents.personDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_personDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonDiffChecked
    target = PersonTarget()

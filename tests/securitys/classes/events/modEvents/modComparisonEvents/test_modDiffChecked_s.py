"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modComparisonEvents.modDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_modDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModDiffChecked
    target = ModTarget()

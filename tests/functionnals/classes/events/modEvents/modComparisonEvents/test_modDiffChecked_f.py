"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modComparisonEvents.modDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_modDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModDiffChecked
    target = ModTarget()

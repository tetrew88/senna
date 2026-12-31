"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerComparisonEvents.elementManagerDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerDiffChecked
    target = ElementManagerTarget()
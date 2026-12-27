"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentComparisonEvents.systemComponentDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentDiffChecked
    target = SystemComponentTarget()

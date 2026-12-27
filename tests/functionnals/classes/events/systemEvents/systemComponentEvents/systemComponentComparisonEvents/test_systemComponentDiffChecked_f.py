"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentComparisonEvents.systemComponentDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentDiffChecked
    target = SystemComponentTarget()

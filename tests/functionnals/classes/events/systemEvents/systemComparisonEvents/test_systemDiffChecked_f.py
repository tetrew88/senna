"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComparisonEvents.systemDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemDiffChecked
    target = SystemTarget()

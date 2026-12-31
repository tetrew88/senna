"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerComparisonEvents.elementManagerDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerDiffChecked
    target = ElementManagerTarget()
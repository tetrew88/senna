"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileComparisonEvents.domicileDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileDiffChecked
    target = DomicileTarget()
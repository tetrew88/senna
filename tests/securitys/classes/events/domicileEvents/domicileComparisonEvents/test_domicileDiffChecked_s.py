"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileComparisonEvents.domicileDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileDiffChecked
    target = DomicileTarget()
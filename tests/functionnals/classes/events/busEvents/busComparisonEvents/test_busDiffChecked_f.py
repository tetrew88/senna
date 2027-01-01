"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busComparisonEvents.busDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_busDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusDiffChecked
    target = BusTarget()

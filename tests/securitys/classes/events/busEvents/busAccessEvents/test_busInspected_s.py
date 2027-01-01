"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busAccessEvents.busInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_busInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusInspected
    target = BusTarget()

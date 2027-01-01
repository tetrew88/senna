"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_busConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusConformityChecked
    target = BusTarget()

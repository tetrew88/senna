"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_busConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusConformityChecked
    target = BusTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_busStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusStateChanged
    target = BusTarget()

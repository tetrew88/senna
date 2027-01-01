"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busAccessEvents.busInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_busInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusInspected
    target = BusTarget()

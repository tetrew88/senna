"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_busLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusLocked
    target = BusTarget()

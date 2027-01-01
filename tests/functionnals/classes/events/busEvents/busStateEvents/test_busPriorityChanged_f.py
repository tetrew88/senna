"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_busPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusPriorityChanged
    target = BusTarget()

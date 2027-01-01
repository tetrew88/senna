"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_busPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusPriorityChanged
    target = BusTarget()

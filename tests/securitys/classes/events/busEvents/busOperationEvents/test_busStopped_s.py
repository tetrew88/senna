"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busOperationEvents.busStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_busStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusStopped
    target = BusTarget()

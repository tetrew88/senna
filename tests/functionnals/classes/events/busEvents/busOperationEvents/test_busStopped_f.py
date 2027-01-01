"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busOperationEvents.busStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_busStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusStopped
    target = BusTarget()

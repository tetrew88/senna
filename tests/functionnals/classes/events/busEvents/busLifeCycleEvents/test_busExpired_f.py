"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busLifeCycleEvents.busExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_busExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusExpired
    target = BusTarget()

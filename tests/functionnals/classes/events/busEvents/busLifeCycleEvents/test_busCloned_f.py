"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busLifeCycleEvents.busCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_busCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusCloned
    target = BusTarget()

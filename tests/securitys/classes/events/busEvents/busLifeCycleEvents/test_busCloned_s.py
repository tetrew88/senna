"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busLifeCycleEvents.busCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_busCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusCloned
    target = BusTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busOperationEvents.busStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_busStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusStarted
    target = BusTarget()

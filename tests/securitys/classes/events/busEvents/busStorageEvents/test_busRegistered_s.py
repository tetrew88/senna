"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStorageEvents.busRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_busRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusRegistered
    target = BusTarget()

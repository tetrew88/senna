"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStorageEvents.busUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_busUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusUnregistered
    target = BusTarget()

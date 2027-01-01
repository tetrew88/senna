"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStorageEvents.busSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_busSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusSaved
    target = BusTarget()

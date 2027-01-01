"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStorageEvents.busSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_busSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusSaved
    target = BusTarget()

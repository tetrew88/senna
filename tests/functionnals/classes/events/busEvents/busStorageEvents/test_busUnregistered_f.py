"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStorageEvents.busUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_busUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusUnregistered
    target = BusTarget()

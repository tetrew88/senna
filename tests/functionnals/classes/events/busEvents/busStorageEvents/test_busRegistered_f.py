"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStorageEvents.busRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_busRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusRegistered
    target = BusTarget()

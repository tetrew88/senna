"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStorageEvents.busLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_busLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusLoaded
    target = BusTarget()

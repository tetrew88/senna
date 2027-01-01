"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStorageEvents.busLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_busLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusLoaded
    target = BusTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busSerializationEvents.busSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_busSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusSerialized
    target = BusTarget()

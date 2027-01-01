"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busSerializationEvents.busDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_busDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusDeserialized
    target = BusTarget()

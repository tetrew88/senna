"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramSerializationEvents.ramDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamDeserialized
    target = RamTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramSerializationEvents.ramSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamSerialized
    target = RamTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramSerializationEvents.ramDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamDeserialized
    target = RamTarget()

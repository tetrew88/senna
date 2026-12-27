"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramSerializationEvents.ramSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamSerialized
    target = RamTarget()

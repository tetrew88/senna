"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamDisabled
    target = RamTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamExpired
    target = RamTarget()

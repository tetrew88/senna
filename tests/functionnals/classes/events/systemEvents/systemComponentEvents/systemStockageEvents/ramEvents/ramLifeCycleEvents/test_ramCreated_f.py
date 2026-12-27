"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamCreated
    target = RamTarget()

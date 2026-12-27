"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamUpdated
    target = RamTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramRefreshed import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramRefreshed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamRefreshed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamRefreshed
    target = RamTarget()

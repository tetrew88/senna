"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageCloned
    target = SystemStockageTarget()

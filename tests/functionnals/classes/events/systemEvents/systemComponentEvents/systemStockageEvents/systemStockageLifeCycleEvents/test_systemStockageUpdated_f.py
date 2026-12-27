"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageUpdated
    target = SystemStockageTarget()

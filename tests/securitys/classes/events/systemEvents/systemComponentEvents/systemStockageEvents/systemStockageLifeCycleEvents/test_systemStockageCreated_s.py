"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageCreated
    target = SystemStockageTarget()

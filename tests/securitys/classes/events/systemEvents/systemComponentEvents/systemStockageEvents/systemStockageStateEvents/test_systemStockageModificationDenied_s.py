"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageModificationDenied
    target = SystemStockageTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageModificationDenied
    target = SystemStockageTarget()

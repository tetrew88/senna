"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageCreated
    target = SystemStockageTarget()

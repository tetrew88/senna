"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageTagsEvents.systemStockageTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageTagsUpdated
    target = SystemStockageTarget()

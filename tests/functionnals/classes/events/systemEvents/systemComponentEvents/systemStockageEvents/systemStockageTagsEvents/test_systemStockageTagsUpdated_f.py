"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageTagsEvents.systemStockageTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageTagsUpdated
    target = SystemStockageTarget()

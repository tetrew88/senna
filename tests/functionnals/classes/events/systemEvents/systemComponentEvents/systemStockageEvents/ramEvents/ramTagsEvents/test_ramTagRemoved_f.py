"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramTagsEvents.ramTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamTagRemoved
    target = RamTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramTagsEvents.ramTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamTagAdded
    target = RamTarget()

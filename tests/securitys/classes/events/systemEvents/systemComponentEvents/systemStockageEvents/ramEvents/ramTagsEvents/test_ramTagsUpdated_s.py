"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramTagsEvents.ramTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamTagsUpdated
    target = RamTarget()

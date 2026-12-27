"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramTagsEvents.ramTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamTagsUpdated
    target = RamTarget()

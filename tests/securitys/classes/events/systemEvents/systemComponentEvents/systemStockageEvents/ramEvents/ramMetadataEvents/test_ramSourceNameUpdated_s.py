"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramMetadataEvents.ramSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamSourceNameUpdated
    target = RamTarget()

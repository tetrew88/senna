"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramMetadataEvents.ramMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamMetadataEvent
    target = RamTarget()

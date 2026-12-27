"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramMetadataEvents.ramMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamMetadataEvent
    target = RamTarget()

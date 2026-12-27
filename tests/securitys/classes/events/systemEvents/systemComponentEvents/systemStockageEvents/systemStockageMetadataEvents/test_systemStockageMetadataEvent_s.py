"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageMetadataEvents.systemStockageMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageMetadataEvent
    target = SystemStockageTarget()

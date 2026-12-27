"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageMetadataEvents.systemStockageMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageMetadataEvent
    target = SystemStockageTarget()

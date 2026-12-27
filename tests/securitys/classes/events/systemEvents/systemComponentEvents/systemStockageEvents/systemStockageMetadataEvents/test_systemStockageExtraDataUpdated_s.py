"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageMetadataEvents.systemStockageExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageExtraDataUpdated
    target = SystemStockageTarget()

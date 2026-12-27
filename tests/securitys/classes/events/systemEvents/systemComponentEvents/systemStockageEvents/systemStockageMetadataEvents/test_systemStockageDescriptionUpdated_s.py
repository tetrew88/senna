"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageMetadataEvents.systemStockageDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageDescriptionUpdated
    target = SystemStockageTarget()

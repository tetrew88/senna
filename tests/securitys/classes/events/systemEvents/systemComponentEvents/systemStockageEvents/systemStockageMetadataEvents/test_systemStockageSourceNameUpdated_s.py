"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageMetadataEvents.systemStockageSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageSourceNameUpdated
    target = SystemStockageTarget()

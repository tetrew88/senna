"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageAccessEvents.systemStockageChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageChecksumVerified
    target = SystemStockageTarget()

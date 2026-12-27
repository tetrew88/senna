"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramAccessEvents.ramChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamChecksumVerified
    target = RamTarget()

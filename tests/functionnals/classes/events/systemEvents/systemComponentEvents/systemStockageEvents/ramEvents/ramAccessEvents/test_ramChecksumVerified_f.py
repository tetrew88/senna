"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramAccessEvents.ramChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamChecksumVerified
    target = RamTarget()

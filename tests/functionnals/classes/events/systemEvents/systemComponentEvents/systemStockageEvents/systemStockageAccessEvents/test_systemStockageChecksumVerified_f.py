"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageAccessEvents.systemStockageChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageChecksumVerified
    target = SystemStockageTarget()

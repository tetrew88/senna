"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageMetadataEvents.systemStockageExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageExtraDataUpdated
    target = SystemStockageTarget()

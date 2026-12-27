"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageMetadataEvents.systemStockageDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageDescriptionUpdated
    target = SystemStockageTarget()

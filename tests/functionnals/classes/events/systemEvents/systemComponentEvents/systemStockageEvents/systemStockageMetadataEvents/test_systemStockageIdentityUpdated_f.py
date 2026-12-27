"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageMetadataEvents.systemStockageIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageIdentityUpdated
    target = SystemStockageTarget()

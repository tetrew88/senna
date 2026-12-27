"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageMetadataEvents.systemStockageSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageSourceNameUpdated
    target = SystemStockageTarget()

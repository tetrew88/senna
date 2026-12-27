"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramMetadataEvents.ramSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamSourceNameUpdated
    target = RamTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramMetadataEvents.ramExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamExtraDataUpdated
    target = RamTarget()

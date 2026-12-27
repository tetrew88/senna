"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramMetadataEvents.ramIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamIdentityUpdated
    target = RamTarget()

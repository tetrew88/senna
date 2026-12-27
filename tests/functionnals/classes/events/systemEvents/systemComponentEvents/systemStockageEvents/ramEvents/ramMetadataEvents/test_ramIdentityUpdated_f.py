"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramMetadataEvents.ramIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamIdentityUpdated
    target = RamTarget()

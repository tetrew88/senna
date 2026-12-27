"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramMetadataEvents.ramDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamDescriptionUpdated
    target = RamTarget()

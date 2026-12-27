"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramMetadataEvents.ramDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamDescriptionUpdated
    target = RamTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamActivated
    target = RamTarget()

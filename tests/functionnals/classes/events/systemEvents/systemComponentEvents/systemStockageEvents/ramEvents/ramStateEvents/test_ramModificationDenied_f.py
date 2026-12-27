"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamModificationDenied
    target = RamTarget()

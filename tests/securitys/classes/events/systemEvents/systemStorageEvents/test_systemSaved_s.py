"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemSaved
    target = SystemTarget()

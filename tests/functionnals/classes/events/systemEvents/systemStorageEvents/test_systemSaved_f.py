"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemSaved
    target = SystemTarget()

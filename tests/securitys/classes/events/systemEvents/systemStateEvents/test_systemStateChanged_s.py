"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStateChanged
    target = SystemTarget()

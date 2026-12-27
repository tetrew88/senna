"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemLocked
    target = SystemTarget()

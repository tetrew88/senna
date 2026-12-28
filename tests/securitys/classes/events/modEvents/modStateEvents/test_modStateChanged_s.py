"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_modStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModStateChanged
    target = ModTarget()

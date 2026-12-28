"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modAccessEvents.modInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_modInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModInspected
    target = ModTarget()

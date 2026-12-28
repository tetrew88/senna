"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_modConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModConformityChecked
    target = ModTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_modConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModConformityChecked
    target = ModTarget()

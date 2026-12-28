"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modAccessEvents.modInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_modInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModInspected
    target = ModTarget()

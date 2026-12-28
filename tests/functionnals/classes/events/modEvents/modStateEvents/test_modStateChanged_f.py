"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_modStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModStateChanged
    target = ModTarget()

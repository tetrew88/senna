"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_modPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModPriorityChanged
    target = ModTarget()

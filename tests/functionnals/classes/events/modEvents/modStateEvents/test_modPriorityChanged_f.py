"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_modPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModPriorityChanged
    target = ModTarget()

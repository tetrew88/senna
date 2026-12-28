"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_modCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModCloned
    target = ModTarget()

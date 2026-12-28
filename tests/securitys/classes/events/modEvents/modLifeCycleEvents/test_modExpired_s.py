"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_modExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModExpired
    target = ModTarget()

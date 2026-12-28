"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_modExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModExpired
    target = ModTarget()

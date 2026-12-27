"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemExpired
    target = SystemTarget()

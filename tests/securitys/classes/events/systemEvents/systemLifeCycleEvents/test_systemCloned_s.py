"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemCloned
    target = SystemTarget()

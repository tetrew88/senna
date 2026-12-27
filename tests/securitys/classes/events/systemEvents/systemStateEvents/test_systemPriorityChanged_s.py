"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemPriorityChanged
    target = SystemTarget()

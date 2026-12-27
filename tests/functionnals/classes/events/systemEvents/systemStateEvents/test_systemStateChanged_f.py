"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStateChanged
    target = SystemTarget()

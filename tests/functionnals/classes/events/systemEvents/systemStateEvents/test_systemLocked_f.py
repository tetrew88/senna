"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemLocked
    target = SystemTarget()

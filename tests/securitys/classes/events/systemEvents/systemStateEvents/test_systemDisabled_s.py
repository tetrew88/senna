"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemDisabled
    target = SystemTarget()

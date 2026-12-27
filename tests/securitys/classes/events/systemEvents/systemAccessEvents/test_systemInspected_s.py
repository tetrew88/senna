"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemAccessEvents.systemInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemInspected
    target = SystemTarget()

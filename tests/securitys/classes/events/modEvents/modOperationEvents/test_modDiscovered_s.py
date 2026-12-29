"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modDiscovered import *
from tests.commons.commonTargetEventTests_s import *

class Test_modDiscovered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModDiscovered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModDiscovered
    target = ModTarget()

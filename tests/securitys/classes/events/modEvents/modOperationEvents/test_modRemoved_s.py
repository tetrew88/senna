"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_modRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModRemoved
    target = ModTarget()

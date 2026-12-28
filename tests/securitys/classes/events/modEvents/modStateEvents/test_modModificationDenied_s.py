"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_modModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModModificationDenied
    target = ModTarget()

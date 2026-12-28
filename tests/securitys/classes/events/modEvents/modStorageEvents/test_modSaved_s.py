"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStorageEvents.modSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_modSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModSaved
    target = ModTarget()

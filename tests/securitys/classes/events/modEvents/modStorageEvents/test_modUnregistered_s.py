"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStorageEvents.modUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_modUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModUnregistered
    target = ModTarget()

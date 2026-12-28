"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStorageEvents.modLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_modLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModLoaded
    target = ModTarget()

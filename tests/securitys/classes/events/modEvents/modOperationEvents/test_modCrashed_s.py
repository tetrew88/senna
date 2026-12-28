"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modCrashed import *
from tests.commons.commonTargetEventTests_s import *

class Test_modCrashed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModCrashed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModCrashed
    target = ModTarget()

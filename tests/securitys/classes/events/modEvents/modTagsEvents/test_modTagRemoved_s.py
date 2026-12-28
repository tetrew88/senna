"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modTagsEvents.modTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_modTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModTagRemoved
    target = ModTarget()

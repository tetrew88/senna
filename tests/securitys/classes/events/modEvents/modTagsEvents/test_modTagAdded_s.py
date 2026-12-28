"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modTagsEvents.modTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_modTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModTagAdded
    target = ModTarget()

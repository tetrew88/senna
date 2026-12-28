"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modTagsEvents.modTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_modTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModTagsUpdated
    target = ModTarget()

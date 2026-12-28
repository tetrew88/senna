"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modTagsEvents.modTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_modTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModTagsEvent
    target = ModTarget()

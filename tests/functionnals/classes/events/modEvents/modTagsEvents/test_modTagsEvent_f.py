"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modTagsEvents.modTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_modTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModTagsEvent
    target = ModTarget()

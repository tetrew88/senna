"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modTagsEvents.modTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_modTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModTagAdded
    target = ModTarget()

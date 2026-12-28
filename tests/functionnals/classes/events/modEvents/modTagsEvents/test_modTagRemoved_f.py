"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modTagsEvents.modTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_modTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModTagRemoved
    target = ModTarget()

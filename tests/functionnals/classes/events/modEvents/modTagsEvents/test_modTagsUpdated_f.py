"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modTagsEvents.modTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_modTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModTagsUpdated
    target = ModTarget()

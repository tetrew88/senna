"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modCrashed import *
from tests.commons.commonTargetEventTests_f import *

class Test_modCrashed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModCrashed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModCrashed
    target = ModTarget()

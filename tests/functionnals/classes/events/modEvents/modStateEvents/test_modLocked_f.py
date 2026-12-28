"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_modLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModLocked
    target = ModTarget()

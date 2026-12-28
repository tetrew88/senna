"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_modModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModModificationDenied
    target = ModTarget()

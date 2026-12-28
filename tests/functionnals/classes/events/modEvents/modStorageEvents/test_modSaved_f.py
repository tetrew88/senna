"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStorageEvents.modSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_modSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModSaved
    target = ModTarget()

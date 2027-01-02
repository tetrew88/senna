"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStorageEvents.childModeSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeSaved
    target = ChildModeTarget()

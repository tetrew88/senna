"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStorageEvents.childModeStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeStorageEvent
    target = ChildModeTarget()

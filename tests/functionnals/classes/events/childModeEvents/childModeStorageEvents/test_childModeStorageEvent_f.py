"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStorageEvents.childModeStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeStorageEvent
    target = ChildModeTarget()

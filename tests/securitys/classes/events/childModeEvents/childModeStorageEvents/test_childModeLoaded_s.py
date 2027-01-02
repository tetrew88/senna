"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStorageEvents.childModeLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeLoaded
    target = ChildModeTarget()

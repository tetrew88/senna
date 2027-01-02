"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStorageEvents.childModeUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeUnregistered
    target = ChildModeTarget()

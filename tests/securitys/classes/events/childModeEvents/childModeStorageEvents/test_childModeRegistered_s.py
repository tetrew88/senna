"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStorageEvents.childModeRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeRegistered
    target = ChildModeTarget()

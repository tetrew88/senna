"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStorageEvents.childModeSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeSaved
    target = ChildModeTarget()

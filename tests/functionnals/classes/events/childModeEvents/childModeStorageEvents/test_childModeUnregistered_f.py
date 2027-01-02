"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStorageEvents.childModeUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeUnregistered
    target = ChildModeTarget()

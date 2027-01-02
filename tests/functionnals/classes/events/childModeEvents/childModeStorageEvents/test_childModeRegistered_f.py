"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStorageEvents.childModeRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeRegistered
    target = ChildModeTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStorageEvents.childModeLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeLoaded
    target = ChildModeTarget()

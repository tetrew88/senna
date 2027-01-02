"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeInitialized
    target = ChildModeTarget()

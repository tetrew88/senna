"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeInitialized
    target = ChildModeTarget()

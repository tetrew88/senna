"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeLifeCycleEvent
    target = ChildModeTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_modLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModLifeCycleEvent
    target = ModTarget()

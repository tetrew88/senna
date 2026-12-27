"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemLifeCycleEvent
    target = SystemTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_classLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassLifeCycleEvent
    target = MainClassTarget()

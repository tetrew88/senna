"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_classLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassLifeCycleEvent
    target = MainClassTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessLifeCycleEvent
    target = PersonAccessTarget()

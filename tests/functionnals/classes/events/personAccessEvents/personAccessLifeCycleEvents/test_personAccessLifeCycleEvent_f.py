"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessLifeCycleEvent
    target = PersonAccessTarget()

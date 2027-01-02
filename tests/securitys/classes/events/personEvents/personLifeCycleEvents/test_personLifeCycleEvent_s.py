"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonLifeCycleEvent
    target = PersonTarget()

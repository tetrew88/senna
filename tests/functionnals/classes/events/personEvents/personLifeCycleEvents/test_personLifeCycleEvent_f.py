"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonLifeCycleEvent
    target = PersonTarget()

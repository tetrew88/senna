"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationLifeCycleEvent
    target = ApplicationTarget()

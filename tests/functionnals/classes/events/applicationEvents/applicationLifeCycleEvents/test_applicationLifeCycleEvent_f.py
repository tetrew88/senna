"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationLifeCycleEvent
    target = ApplicationTarget()

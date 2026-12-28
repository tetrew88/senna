"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationEvent
    target = ApplicationTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationStateEvent
    target = ApplicationTarget()

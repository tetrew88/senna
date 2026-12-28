"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationStateEvent
    target = ApplicationTarget()

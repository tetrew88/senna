"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationEvent
    target = ApplicationTarget()

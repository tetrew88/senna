"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationStateChanged
    target = ApplicationTarget()

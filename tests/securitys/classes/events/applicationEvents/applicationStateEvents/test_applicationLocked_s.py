"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationLocked
    target = ApplicationTarget()

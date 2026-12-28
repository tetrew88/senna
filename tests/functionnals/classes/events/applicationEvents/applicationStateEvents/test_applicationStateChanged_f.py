"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationStateChanged
    target = ApplicationTarget()

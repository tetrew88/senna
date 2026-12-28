"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationLocked
    target = ApplicationTarget()

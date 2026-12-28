"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.applicationUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationUnlockedError
    target = ApplicationTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.applicationUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationUnlockedError
    target = ApplicationTarget()

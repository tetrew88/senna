"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.applicationLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationLockedError
    target = ApplicationTarget()

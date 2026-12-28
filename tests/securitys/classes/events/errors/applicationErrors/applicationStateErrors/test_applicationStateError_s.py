"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.applicationStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationStateError
    target = ApplicationTarget()

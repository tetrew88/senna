"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.applicationActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationActiveError
    target = ApplicationTarget()

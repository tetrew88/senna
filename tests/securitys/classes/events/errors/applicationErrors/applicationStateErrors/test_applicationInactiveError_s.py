"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.applicationInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationInactiveError
    target = ApplicationTarget()

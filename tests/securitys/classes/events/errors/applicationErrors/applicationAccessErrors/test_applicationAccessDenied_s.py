"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationAccessErrors.applicationAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationAccessDenied
    target = ApplicationTarget()

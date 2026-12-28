"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationAccessErrors.applicationAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationAccessError
    target = ApplicationTarget()

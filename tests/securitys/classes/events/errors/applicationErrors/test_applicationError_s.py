"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationError
    target = ApplicationTarget()

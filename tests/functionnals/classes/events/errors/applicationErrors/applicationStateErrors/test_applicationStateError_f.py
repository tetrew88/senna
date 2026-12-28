"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.applicationStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationStateError
    target = ApplicationTarget()

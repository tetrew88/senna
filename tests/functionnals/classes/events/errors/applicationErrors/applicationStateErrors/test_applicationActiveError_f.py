"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.applicationActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationActiveError
    target = ApplicationTarget()

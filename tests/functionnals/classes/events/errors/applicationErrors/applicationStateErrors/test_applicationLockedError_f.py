"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.applicationLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationLockedError
    target = ApplicationTarget()

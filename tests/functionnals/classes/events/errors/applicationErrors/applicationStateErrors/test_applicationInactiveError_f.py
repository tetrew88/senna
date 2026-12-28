"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.applicationInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationInactiveError
    target = ApplicationTarget()

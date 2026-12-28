"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationAccessErrors.applicationAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationAccessDenied
    target = ApplicationTarget()

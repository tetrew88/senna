"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationAccessErrors.applicationAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationAccessError
    target = ApplicationTarget()

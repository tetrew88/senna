"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.applicationReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationReadOnlyError
    target = ApplicationTarget()

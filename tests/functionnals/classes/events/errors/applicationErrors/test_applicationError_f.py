"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationError
    target = ApplicationTarget()

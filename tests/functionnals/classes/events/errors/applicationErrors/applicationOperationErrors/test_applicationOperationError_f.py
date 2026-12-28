"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.applicationOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationOperationError
    target = ApplicationTarget()

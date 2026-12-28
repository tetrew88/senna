"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.applicationOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationOperationError
    target = ApplicationTarget()

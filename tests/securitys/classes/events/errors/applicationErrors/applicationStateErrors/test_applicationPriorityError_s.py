"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.applicationPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationPriorityError
    target = ApplicationTarget()

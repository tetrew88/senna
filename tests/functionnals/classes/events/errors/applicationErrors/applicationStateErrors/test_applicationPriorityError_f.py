"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.applicationPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationPriorityError
    target = ApplicationTarget()

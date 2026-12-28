"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.failedActivateApplication import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateApplication_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateApplication

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateApplication
    target = ApplicationTarget()

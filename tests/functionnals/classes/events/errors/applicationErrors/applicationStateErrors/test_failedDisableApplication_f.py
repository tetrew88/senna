"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.failedDisableApplication import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableApplication_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableApplication

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableApplication
    target = ApplicationTarget()

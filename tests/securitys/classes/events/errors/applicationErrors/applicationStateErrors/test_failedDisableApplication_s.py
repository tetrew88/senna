"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.failedDisableApplication import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableApplication_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableApplication

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableApplication
    target = ApplicationTarget()

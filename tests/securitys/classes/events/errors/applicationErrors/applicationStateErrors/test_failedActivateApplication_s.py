"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.failedActivateApplication import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateApplication_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateApplication

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateApplication
    target = ApplicationTarget()

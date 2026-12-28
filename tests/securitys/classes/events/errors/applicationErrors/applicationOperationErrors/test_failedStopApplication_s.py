"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.failedStopApplication import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopApplication_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopApplication

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopApplication
    target = ApplicationTarget()

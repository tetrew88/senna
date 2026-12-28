"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.failedStopApplication import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopApplication_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopApplication

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStopApplication
    target = ApplicationTarget()

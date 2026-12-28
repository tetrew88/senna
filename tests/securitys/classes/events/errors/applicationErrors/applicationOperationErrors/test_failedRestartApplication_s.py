"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.failedRestartApplication import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRestartApplication_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRestartApplication

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRestartApplication
    target = ApplicationTarget()

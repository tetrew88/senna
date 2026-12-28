"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.failedRestartApplication import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRestartApplication_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRestartApplication

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRestartApplication
    target = ApplicationTarget()

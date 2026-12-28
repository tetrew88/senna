"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.failedStartApplication import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartApplication_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartApplication

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartApplication
    target = ApplicationTarget()

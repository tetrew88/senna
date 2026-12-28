"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.failedStartApplication import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartApplication_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartApplication

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartApplication
    target = ApplicationTarget()

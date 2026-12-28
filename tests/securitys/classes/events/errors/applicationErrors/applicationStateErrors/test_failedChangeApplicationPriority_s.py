"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.failedChangeApplicationPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeApplicationPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeApplicationPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeApplicationPriority
    target = ApplicationTarget()

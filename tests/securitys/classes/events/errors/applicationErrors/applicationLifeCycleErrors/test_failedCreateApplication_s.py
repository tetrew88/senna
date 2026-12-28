"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.failedCreateApplication import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateApplication_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateApplication

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateApplication
    target = ApplicationTarget()

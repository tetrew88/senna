"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.failedUpdateApplication import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateApplication_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateApplication

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateApplication
    target = ApplicationTarget()

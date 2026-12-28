"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.failedInitializeApplication import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeApplication_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeApplication

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeApplication
    target = ApplicationTarget()

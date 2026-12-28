"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.failedCloneApplication import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneApplication_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneApplication

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneApplication
    target = ApplicationTarget()

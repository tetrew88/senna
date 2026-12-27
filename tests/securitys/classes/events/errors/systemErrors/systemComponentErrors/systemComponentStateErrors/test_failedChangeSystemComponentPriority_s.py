"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedChangeSystemComponentPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeSystemComponentPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeSystemComponentPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeSystemComponentPriority
    target = SystemComponentTarget()

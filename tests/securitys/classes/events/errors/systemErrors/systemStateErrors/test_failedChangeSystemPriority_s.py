"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedChangeSystemPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeSystemPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeSystemPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeSystemPriority
    target = SystemTarget()

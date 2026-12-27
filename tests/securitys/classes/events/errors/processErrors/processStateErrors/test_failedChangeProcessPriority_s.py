"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.failedChangeProcessPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeProcessPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeProcessPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeProcessPriority
    target = ProcessTarget()

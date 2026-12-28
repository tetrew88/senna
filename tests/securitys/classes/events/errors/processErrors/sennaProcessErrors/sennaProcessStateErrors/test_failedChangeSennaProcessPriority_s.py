"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.failedChangeSennaProcessPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeSennaProcessPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeSennaProcessPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeSennaProcessPriority
    target = SennaProcessTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.failedChangeSennaProcessPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeSennaProcessPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeSennaProcessPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeSennaProcessPriority
    target = SennaProcessTarget()

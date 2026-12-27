"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.failedChangeProcessPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeProcessPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeProcessPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeProcessPriority
    target = ProcessTarget()

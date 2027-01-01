"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.failedChangeBusPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeBusPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeBusPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeBusPriority
    target = BusTarget()

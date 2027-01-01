"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.failedChangeBusPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeBusPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeBusPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeBusPriority
    target = BusTarget()

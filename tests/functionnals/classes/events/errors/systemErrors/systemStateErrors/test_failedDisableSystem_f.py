"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedDisableSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableSystem
    target = SystemTarget()

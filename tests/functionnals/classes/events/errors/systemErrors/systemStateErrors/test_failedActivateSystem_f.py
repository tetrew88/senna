"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedActivateSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateSystem
    target = SystemTarget()

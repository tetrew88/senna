"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedUpdateSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystem
    target = SystemTarget()

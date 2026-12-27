"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedCloneSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneSystem
    target = SystemTarget()

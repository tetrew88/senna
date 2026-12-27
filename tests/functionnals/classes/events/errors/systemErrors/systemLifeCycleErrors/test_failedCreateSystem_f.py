"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedCreateSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateSystem
    target = SystemTarget()

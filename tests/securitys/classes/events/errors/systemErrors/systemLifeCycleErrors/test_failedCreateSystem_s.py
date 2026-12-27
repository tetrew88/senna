"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedCreateSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateSystem
    target = SystemTarget()

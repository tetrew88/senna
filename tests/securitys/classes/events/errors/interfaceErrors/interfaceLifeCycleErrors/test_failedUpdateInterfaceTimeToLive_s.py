"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.failedUpdateInterfaceTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateInterfaceTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateInterfaceTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateInterfaceTimeToLive
    target = InterfaceTarget()

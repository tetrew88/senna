"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.failedResetInterfaceTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetInterfaceTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetInterfaceTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetInterfaceTimeToLive
    target = InterfaceTarget()

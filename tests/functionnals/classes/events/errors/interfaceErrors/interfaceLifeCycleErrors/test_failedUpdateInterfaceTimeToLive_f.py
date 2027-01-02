"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.failedUpdateInterfaceTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateInterfaceTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateInterfaceTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateInterfaceTimeToLive
    target = InterfaceTarget()

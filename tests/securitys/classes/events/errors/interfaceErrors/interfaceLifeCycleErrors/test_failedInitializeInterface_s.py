"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.failedInitializeInterface import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeInterface_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeInterface

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeInterface
    target = InterfaceTarget()

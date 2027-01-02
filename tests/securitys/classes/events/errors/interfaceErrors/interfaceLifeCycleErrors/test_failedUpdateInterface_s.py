"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.failedUpdateInterface import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateInterface_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateInterface

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateInterface
    target = InterfaceTarget()

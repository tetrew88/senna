"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.failedCreateInterface import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateInterface_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateInterface

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateInterface
    target = InterfaceTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.failedCloneInterface import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneInterface_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneInterface

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneInterface
    target = InterfaceTarget()

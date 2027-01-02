"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceOperationErrors.interfaceRestartLimitReached import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceRestartLimitReached_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceRestartLimitReached

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceRestartLimitReached
    target = InterfaceTarget()

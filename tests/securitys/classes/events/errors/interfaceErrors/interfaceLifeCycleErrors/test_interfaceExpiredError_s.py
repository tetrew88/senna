"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.interfaceExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceExpiredError
    target = InterfaceTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.interfaceLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceLifeCycleError
    target = InterfaceTarget()

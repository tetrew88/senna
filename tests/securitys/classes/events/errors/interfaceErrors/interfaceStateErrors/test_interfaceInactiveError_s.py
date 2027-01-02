"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.interfaceInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceInactiveError
    target = InterfaceTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.interfaceStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceStateError
    target = InterfaceTarget()

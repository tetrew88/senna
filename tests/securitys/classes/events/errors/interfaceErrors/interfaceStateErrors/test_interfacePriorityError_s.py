"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.interfacePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfacePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfacePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfacePriorityError
    target = InterfaceTarget()

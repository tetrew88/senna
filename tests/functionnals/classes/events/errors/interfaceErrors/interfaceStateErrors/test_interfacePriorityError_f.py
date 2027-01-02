"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.interfacePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfacePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfacePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfacePriorityError
    target = InterfaceTarget()

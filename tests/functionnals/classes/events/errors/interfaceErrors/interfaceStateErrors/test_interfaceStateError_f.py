"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.interfaceStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceStateError
    target = InterfaceTarget()

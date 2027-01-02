"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.interfaceInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceInactiveError
    target = InterfaceTarget()

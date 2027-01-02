"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.interfaceLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceLockedError
    target = InterfaceTarget()

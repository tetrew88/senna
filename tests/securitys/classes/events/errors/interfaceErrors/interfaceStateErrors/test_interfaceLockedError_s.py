"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.interfaceLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceLockedError
    target = InterfaceTarget()

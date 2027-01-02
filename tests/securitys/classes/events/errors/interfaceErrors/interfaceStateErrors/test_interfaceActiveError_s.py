"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.interfaceActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceActiveError
    target = InterfaceTarget()

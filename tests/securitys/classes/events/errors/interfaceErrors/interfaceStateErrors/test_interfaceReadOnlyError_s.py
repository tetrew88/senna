"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.interfaceReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceReadOnlyError
    target = InterfaceTarget()

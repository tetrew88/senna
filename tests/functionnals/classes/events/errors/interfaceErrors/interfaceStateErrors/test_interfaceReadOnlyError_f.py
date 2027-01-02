"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.interfaceReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceReadOnlyError
    target = InterfaceTarget()

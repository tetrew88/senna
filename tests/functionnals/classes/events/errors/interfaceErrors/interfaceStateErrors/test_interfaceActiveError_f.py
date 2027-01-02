"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.interfaceActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceActiveError
    target = InterfaceTarget()

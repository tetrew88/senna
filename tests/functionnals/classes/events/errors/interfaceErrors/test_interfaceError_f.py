"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceError import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceError
    target = InterfaceTarget()

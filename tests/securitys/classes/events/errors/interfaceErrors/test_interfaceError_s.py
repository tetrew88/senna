"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceError import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceError
    target = InterfaceTarget()

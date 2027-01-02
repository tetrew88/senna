"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceAccessErrors.interfaceAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceAccessError
    target = InterfaceTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceAccessErrors.interfaceAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceAccessError
    target = InterfaceTarget()

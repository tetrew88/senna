"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceAccessErrors.interfaceAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceAccessDenied
    target = InterfaceTarget()

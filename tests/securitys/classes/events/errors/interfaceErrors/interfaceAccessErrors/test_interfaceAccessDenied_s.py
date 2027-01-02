"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceAccessErrors.interfaceAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceAccessDenied
    target = InterfaceTarget()

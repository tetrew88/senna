"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceNotConform
    target = InterfaceTarget()

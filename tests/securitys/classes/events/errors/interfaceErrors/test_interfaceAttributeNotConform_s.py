"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceAttributeNotConform
    target = InterfaceTarget()

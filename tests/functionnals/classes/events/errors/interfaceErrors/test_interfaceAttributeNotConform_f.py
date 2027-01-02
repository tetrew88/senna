"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceAttributeNotConform
    target = InterfaceTarget()

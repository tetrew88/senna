"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceNotConform
    target = InterfaceTarget()

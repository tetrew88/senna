"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.interfaceLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceLifeCycleError
    target = InterfaceTarget()

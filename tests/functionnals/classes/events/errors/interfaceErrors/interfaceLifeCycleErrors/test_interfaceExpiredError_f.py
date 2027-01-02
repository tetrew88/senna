"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.interfaceExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceExpiredError
    target = InterfaceTarget()

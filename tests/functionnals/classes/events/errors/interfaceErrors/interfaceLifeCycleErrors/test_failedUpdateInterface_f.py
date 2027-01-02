"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.failedUpdateInterface import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateInterface_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateInterface

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateInterface
    target = InterfaceTarget()

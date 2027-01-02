"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.failedInitializeInterface import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeInterface_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeInterface

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeInterface
    target = InterfaceTarget()

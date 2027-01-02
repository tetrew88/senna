"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.failedCreateInterface import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateInterface_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateInterface

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateInterface
    target = InterfaceTarget()

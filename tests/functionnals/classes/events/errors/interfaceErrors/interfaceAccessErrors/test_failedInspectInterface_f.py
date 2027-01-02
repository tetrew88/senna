"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceAccessErrors.failedInspectInterface import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectInterface_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectInterface

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectInterface
    target = InterfaceTarget()

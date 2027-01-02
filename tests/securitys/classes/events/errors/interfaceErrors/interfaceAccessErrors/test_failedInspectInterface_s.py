"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceAccessErrors.failedInspectInterface import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectInterface_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectInterface

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectInterface
    target = InterfaceTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.failedChangeInterfacePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeInterfacePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeInterfacePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeInterfacePriority
    target = InterfaceTarget()

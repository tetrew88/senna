"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.failedCheckInterfaceConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckInterfaceConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckInterfaceConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckInterfaceConformity
    target = InterfaceTarget()

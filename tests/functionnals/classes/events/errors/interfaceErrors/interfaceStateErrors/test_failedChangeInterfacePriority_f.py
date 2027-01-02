"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.failedChangeInterfacePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeInterfacePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeInterfacePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeInterfacePriority
    target = InterfaceTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.failedCheckInterfaceConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckInterfaceConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckInterfaceConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckInterfaceConformity
    target = InterfaceTarget()

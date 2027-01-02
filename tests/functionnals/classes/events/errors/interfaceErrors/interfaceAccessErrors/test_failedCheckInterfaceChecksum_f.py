"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceAccessErrors.failedCheckInterfaceChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckInterfaceChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckInterfaceChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckInterfaceChecksum
    target = InterfaceTarget()

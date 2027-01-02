"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceAccessErrors.invalidInterfaceChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidInterfaceChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidInterfaceChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidInterfaceChecksum
    target = InterfaceTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.failedCheckBusConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBusConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBusConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBusConformity
    target = BusTarget()

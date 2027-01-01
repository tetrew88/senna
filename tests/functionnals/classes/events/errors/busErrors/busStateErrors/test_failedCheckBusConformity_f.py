"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.failedCheckBusConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBusConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBusConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckBusConformity
    target = BusTarget()

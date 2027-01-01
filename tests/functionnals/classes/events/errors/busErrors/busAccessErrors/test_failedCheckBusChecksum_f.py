"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busAccessErrors.failedCheckBusChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBusChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBusChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckBusChecksum
    target = BusTarget()

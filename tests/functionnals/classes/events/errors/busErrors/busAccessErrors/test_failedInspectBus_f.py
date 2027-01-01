"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busAccessErrors.failedInspectBus import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectBus_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectBus

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectBus
    target = BusTarget()

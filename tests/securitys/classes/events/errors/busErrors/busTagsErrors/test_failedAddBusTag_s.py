"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busTagsErrors.failedAddBusTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddBusTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddBusTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddBusTag
    target = BusTarget()

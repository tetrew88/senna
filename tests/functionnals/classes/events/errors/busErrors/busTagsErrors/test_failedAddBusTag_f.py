"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busTagsErrors.failedAddBusTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddBusTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddBusTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddBusTag
    target = BusTarget()

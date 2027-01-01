"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busTagsErrors.failedRemoveBusTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveBusTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveBusTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveBusTag
    target = BusTarget()

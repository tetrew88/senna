"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busTagsErrors.failedUpdateBusTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBusTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBusTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBusTags
    target = BusTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busTagsErrors.failedUpdateBusTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBusTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBusTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBusTags
    target = BusTarget()

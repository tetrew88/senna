"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.failedResetApplicationTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetApplicationTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetApplicationTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetApplicationTimeToLive
    target = ApplicationTarget()

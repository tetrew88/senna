"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.failedResetPersonTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetPersonTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetPersonTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetPersonTimeToLive
    target = PersonTarget()

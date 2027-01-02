"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessLifeCycleErrors.failedResetPersonAccessTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetPersonAccessTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetPersonAccessTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetPersonAccessTimeToLive
    target = PersonAccessTarget()

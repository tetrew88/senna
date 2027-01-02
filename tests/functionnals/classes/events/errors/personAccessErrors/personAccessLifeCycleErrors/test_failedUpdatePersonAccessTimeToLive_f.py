"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessLifeCycleErrors.failedUpdatePersonAccessTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonAccessTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonAccessTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonAccessTimeToLive
    target = PersonAccessTarget()

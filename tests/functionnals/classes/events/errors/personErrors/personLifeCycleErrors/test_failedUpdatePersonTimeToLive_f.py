"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.failedUpdatePersonTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonTimeToLive
    target = PersonTarget()

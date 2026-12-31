"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.failedResetElementManagerTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetElementManagerTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetElementManagerTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetElementManagerTimeToLive
    target = ElementManagerTarget()
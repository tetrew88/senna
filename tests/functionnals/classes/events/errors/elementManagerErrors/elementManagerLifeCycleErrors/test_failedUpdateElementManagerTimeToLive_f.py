"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.failedUpdateElementManagerTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateElementManagerTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateElementManagerTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateElementManagerTimeToLive
    target = ElementManagerTarget()
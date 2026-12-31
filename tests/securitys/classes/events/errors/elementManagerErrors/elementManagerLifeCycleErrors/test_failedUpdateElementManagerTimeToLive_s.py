"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.failedUpdateElementManagerTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateElementManagerTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateElementManagerTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateElementManagerTimeToLive
    target = ElementManagerTarget()
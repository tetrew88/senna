"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedResetSystemComponentTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetSystemComponentTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetSystemComponentTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetSystemComponentTimeToLive
    target = SystemComponentTarget()

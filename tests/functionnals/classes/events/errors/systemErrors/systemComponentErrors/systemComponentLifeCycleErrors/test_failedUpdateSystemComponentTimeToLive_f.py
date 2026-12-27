"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedUpdateSystemComponentTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemComponentTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemComponentTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemComponentTimeToLive
    target = SystemComponentTarget()

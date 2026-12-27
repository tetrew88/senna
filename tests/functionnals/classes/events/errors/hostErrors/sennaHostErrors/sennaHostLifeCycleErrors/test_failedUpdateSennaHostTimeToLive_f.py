"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.failedUpdateSennaHostTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSennaHostTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSennaHostTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSennaHostTimeToLive
    target = SennaHostTarget()

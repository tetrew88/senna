"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.failedResetExternalHostTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetExternalHostTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetExternalHostTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetExternalHostTimeToLive
    target = ExternalHostTarget()

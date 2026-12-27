"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.failedUpdateExternalHostTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateExternalHostTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateExternalHostTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateExternalHostTimeToLive
    target = ExternalHostTarget()

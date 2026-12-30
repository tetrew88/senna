"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.failedResetDomicileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetDomicileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetDomicileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetDomicileTimeToLive
    target = DomicileTarget()
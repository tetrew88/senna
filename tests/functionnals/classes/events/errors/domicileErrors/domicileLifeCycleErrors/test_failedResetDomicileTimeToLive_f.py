"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.failedResetDomicileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetDomicileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetDomicileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetDomicileTimeToLive
    target = DomicileTarget()
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.failedUpdateDomicileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateDomicileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateDomicileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateDomicileTimeToLive
    target = DomicileTarget()